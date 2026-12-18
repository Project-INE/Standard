"""Exercise Standard receipt metadata and predecessor boundaries with real CLI runs."""

import argparse
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from ine_randomize import POOLS


UTILITY = Path(__file__).with_name("ine_randomize.py")
ENVIRONMENTS = ["small town", "forest", "coastal region", "island"]
MECHANISM = "Python secrets.randbelow(len(eligible_pool)) per delegated dimension"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(path, value):
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return path


def invoke(plan, output, previous=None, predecessor_hash=None):
    args = [sys.executable, "-B", "-X", "utf8", str(UTILITY), str(plan), str(output)]
    if previous is not None:
        args.extend(["--previous", str(previous), "--previous-sha256", predecessor_hash])
    return subprocess.run(args, capture_output=True, encoding="utf-8", check=False)


def success(result, output, number, previous_hash, expected_pool):
    assert result.returncode == 0 and not result.stderr, result
    raw = output.read_bytes()
    receipt = json.loads(raw)
    console = json.loads(result.stdout)
    assert receipt["schema_version"] == "2.0"
    assert receipt["engine_version"] == "2.0"
    assert receipt["receipt_revision"] == console["receipt_revision"] == number
    assert receipt["previous_receipt_sha256"] == previous_hash
    assert receipt["mechanism"] == console["mechanism"] == MECHANISM
    assert console["filename"] == output.name and console["sha256"] == digest(raw)
    draw = receipt["draws"][-1]
    assert draw["dimension"] == "environment" and draw["eligible_pool"] == expected_pool
    index = draw["selected_index"]
    assert type(index) is int and 0 <= index < len(expected_pool)
    assert draw["selected_value"] == expected_pool[index]
    assert console["draws"] == [["environment", index, expected_pool[index]]]
    return raw, receipt, console


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_output_directory", type=Path)
    work = parser.parse_args().new_output_directory.resolve()
    work.mkdir()
    checks = {}

    fixed = [{"dimension": "genre", "value": "historical fiction"},
             {"dimension": "narrative_tense", "value": "Past"}]
    omitted = [{"dimension": name, "reason": "Left to collaborative setup."}
               for name in POOLS if name not in ("genre", "environment", "narrative_tense")]
    plan = write_json(work / "initial-plan.json", {
        "fixed_fields": fixed,
        "omitted_fields": omitted,
        "draws": [{"dimension": "environment", "eligible_pool": ENVIRONMENTS,
                   "reason": "The fixture reserves the setting to these four ordered options."}],
    })
    initial = work / "standard-001.json"
    raw, receipt, console = success(invoke(plan, initial), initial, 1, None, ENVIRONMENTS)
    assert receipt["fixed_fields"] == fixed and receipt["omitted_fields"] == omitted
    assert len(receipt["draws"]) == 1 and not receipt["redraws"]
    assert len(omitted) == 10
    assert receipt["filters"][0]["original_pool"] == POOLS["environment"]
    assert receipt["filters"][0]["eligible_pool"] == ENVIRONMENTS
    checks["standard-initial"] = {"sha256": digest(raw), "console": console}
    preserved = {initial: raw}
    prior_path, prior_raw, prior = initial, raw, receipt

    for revision in (2, 3):
        selected = prior["draws"][-1]["selected_value"]
        old_pool = prior["draws"][-1]["eligible_pool"]
        eligible = [option for option in old_pool if option != selected]
        change = {"redraw": {
            "dimension": "environment",
            "original_draw_index": len(prior["draws"]) - 1,
            "eligible_pool": eligible,
            "reason": f"The fixture rules out the previous selection {selected}.",
            "authorization": "The fixture authorizes exactly one necessary replacement draw.",
        }}
        plan_path = write_json(work / f"redraw-{revision:03d}-plan.json", change)
        output = work / f"standard-{revision:03d}.json"
        predecessor_hash = digest(prior_raw)
        result = invoke(plan_path, output, prior_path, predecessor_hash)
        raw, receipt, console = success(result, output, revision, predecessor_hash, eligible)
        assert receipt["draws"][:-1] == prior["draws"]
        assert receipt["filters"][:-1] == prior["filters"]
        assert receipt["redraws"][:-1] == prior["redraws"]
        assert receipt["redraws"][-1]["original_draw_index"] == len(prior["draws"]) - 1
        assert receipt["redraws"][-1]["replacement_draw_index"] == len(prior["draws"])
        assert receipt["fixed_fields"] == fixed and receipt["omitted_fields"] == omitted
        preserved[output] = raw
        checks[f"standard-redraw-{revision:03d}"] = {
            "sha256": digest(raw), "previous_receipt_sha256": predecessor_hash, "console": console,
        }
        prior_path, prior_raw, prior = output, raw, receipt

    # This fixture is invented for the version gate, with no historical receipt edited.
    legacy = write_json(work / "synthetic-rc3-predecessor.json", {
        "schema_version": "2.0", "engine_version": "2.0-rc.3", "receipt_revision": 1,
        "previous_receipt_sha256": None, "mechanism": MECHANISM,
        "fixed_fields": fixed, "omitted_fields": omitted, "redraws": [],
        "draws": [{"dimension": "environment", "eligible_pool": POOLS["environment"],
                   "selected_index": 0, "selected_value": POOLS["environment"][0]}],
        "filters": [],
    })
    legacy_raw = legacy.read_bytes()
    preserved[legacy] = legacy_raw
    bad_metadata = copy.deepcopy(prior)
    bad_metadata["schema_version"] = "1.0"
    bad = write_json(work / "bad-schema-predecessor.json", bad_metadata)
    malformed = work / "malformed-predecessor.json"
    malformed.write_bytes(b'{"unclosed": [')
    attempts = [
        ("strict-rc3-predecessor", legacy, digest(legacy_raw), "Invalid predecessor metadata"),
        ("wrong-schema-with-valid-hash", bad, digest(bad.read_bytes()), "Invalid predecessor metadata"),
        ("malformed-with-valid-hash", malformed, digest(malformed.read_bytes()), "Draw rejected:"),
        ("wrong-predecessor-hash", initial, "0" * 64, "Predecessor SHA-256 mismatch"),
    ]
    for label, previous, hash_value, message in attempts:
        output = work / (label + "-unexpected-output.json")
        rejected = invoke(plan_path, output, previous, hash_value)
        assert rejected.returncode == 2 and message in rejected.stderr, rejected
        assert not output.exists() and not rejected.stdout
        checks[label] = {"result": "rejected", "stderr": rejected.stderr.strip()}

    for path, expected in preserved.items():
        assert path.read_bytes() == expected
    checks["predecessor-bytes-preserved"] = {path.name: digest(raw) for path, raw in preserved.items()}
    write_json(work / "standard-compatibility-results.json", checks)
    print(json.dumps(checks, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

