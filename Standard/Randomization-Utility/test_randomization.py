"""Bounded CLI tests using real draws and deterministic assertions."""
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from ine_randomize import POOLS

work = Path(sys.argv[1]).resolve()
guide_path = Path(sys.argv[2])
work.mkdir()
utility = Path(__file__).with_name("ine_randomize.py")
mechanism = "Python secrets.randbelow(len(eligible_pool)) per delegated dimension"
results = {}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(name, obj):
    path = work / (name + "-plan.json")
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def cli(label, plan, output=None, previous=None, expected=None, failure=None):
    plan_path = write(label, plan) if isinstance(plan, dict) else plan
    output = output or work / (label + "-receipt.json")
    existed = output.exists()
    args = [sys.executable, str(utility), str(plan_path), str(output)]
    if previous:
        args.extend(["--previous", str(previous), "--previous-sha256", expected or digest(previous)])
    p = subprocess.run(args, capture_output=True, encoding="utf-8",
                       env={**os.environ, "PYTHONIOENCODING": "utf-8"}, check=False)
    if failure:
        assert p.returncode == 2 and failure in p.stderr and output.exists() == existed, p
        results[label] = {"result": "rejected", "stderr": p.stderr.strip()}
        return None
    assert p.returncode == 0, p.stderr
    console = json.loads(p.stdout)
    receipt = json.loads(output.read_bytes())
    assert console["sha256"] == digest(output)
    assert console["mechanism"] == mechanism == receipt["mechanism"]
    assert console["filename"] == output.name
    assert console["draws"] == [[d["dimension"], d["selected_index"], d["selected_value"]]
                                for d in receipt["draws"][-len(console["draws"]):]]
    for draw in receipt["draws"]:
        assert type(draw["selected_index"]) is int
        assert 0 <= draw["selected_index"] < len(draw["eligible_pool"])
        assert draw["eligible_pool"][draw["selected_index"]] == draw["selected_value"]
    results[label] = {"result": "pass", "console": console, "independently_hashed": digest(output)}
    return output, receipt


block = guide_path.read_text(encoding="utf-8").split("## 3.5", 1)[1].split("## 3.6", 1)[0]
guide = {name: values.rstrip(".").split("; ") for name, values in
         re.findall(r"^- ([a-z_]+): (.+)$", block, re.M)}
assert list(guide.items()) == list(POOLS.items()) and len(guide) == 13
results["exact_guide_pools"] = {"result": "pass"}

all_plan = {"fixed_fields": [], "omitted_fields": [], "draws": [{"dimension": n} for n in POOLS]}
a, A = cli("A-unrestricted", all_plan)
assert [x["dimension"] for x in A["draws"]] == list(POOLS)
assert all(d["eligible_pool"] == POOLS[d["dimension"]] for d in A["draws"])
assert A["receipt_revision"] == 1 and A["previous_receipt_sha256"] is None and not A["filters"]

selective = {
    "fixed_fields": [{"dimension": "genre", "value": "mystery"},
                     {"dimension": "narrative_tense", "value": "Present"}],
    "omitted_fields": [{"dimension": n, "reason": "Reserved for collaborative setup."}
                       for n in POOLS if n not in ("genre", "environment", "narrative_tense")],
    "draws": [{"dimension": "environment"}],
}
_, B = cli("B-selective", selective)
assert B["fixed_fields"] == selective["fixed_fields"] and B["omitted_fields"] == selective["omitted_fields"]
assert [d["dimension"] for d in B["draws"]] == ["environment"]

constrained = copy.deepcopy(selective)
constrained["omitted_fields"] = [x for x in constrained["omitted_fields"] if x["dimension"] != "adult_age"]
constrained["draws"] = [
    {"dimension": "adult_age", "eligible_pool": ["51–54", "55–64", "65 or older"],
     "refinements": {"45–54": "51–54"}, "reason": "Player requires protagonist age 51 or older."},
    {"dimension": "environment", "alternative_pool": ["Floating market", "Railway terminus"],
     "alternative_pool_authorization": "Player supplied these two replacement options in this order."},
]
c, C = cli("C-constraints", constrained)
assert C["draws"][0]["eligible_pool"] == ["51–54", "55–64", "65 or older"]
assert C["draws"][1]["eligible_pool"] == ["Floating market", "Railway terminus"]
assert C["filters"][0]["original_pool"] == POOLS["adult_age"]
assert C["filters"][1]["original_pool"] == POOLS["environment"]

baseline = c.read_bytes()
selected = C["draws"][0]["selected_value"]
eligible = [x for x in C["draws"][0]["eligible_pool"] if x != selected]
redraw = {"redraw": {
    "dimension": "adult_age", "original_draw_index": 0, "eligible_pool": eligible,
    "refinements": {"45–54": "51–54"} if "51–54" in eligible else {},
    "reason": f"Player's later requirement specifically excludes the chosen age band {selected}.",
    "authorization": "For this fixture, redraw only the now-incompatible adult-age selection.",
}}
d, D = cli("D-redraw", redraw, previous=c)
assert D["draws"][:-1] == C["draws"] and D["draws"][-1]["dimension"] == "adult_age"
assert D["filters"][:-1] == C["filters"]
assert D["fixed_fields"] == C["fixed_fields"] and D["omitted_fields"] == C["omitted_fields"]
assert D["redraws"] == [{"dimension": "adult_age", "original_draw_index": 0,
                         "replacement_draw_index": 2,
                         "reason": redraw["redraw"]["reason"] + " Authorization: "
                         + redraw["redraw"]["authorization"]}]
assert D["receipt_revision"] == 2 and D["previous_receipt_sha256"] == hashlib.sha256(baseline).hexdigest()
assert c.read_bytes() == baseline
results["F-predecessor-integrity"] = {"result": "pass", "original": digest(c), "linked": D["previous_receipt_sha256"]}

malformed = work / "E-malformed-plan.json"
malformed.write_text('{"fixed_fields":[],"fixed_fields":[]}', encoding="utf-8")
cli("E-malformed", malformed, failure="Duplicate JSON")
overlap = copy.deepcopy(selective)
overlap["omitted_fields"].append({"dimension": "environment", "reason": "Overlaps."})
cli("E-overlap", overlap, failure="Overlapping")
empty = copy.deepcopy(selective)
empty["draws"][0]["eligible_pool"] = []
cli("E-empty", empty, failure="nonblank strings")
reordered = copy.deepcopy(selective)
reordered["draws"][0].update(eligible_pool=["island", "forest"], reason="Reordered test.")
cli("E-reordered", reordered, failure="retain prepared order")
no_alt = copy.deepcopy(constrained)
no_alt["draws"][1].pop("alternative_pool_authorization")
cli("E-unauthorized-alternative", no_alt, failure="explicit authorization")
bad_age = copy.deepcopy(constrained)
bad_age["draws"][0]["refinements"]["45–54"] = "44–54"
cli("E-broadened-age", bad_age, failure="broadens")
bad_ref = copy.deepcopy(redraw)
bad_ref["redraw"]["original_draw_index"] = 1
cli("E-invalid-reference", bad_ref, previous=c, failure="latest draw")
cli("E-stale-reference", redraw, previous=d, failure="latest draw")
cli("E-wrong-hash", redraw, previous=c, expected="0" * 64, failure="SHA-256 mismatch")
no_auth = copy.deepcopy(redraw)
no_auth["redraw"]["authorization"] = ""
cli("E-redraw-without-authorization", no_auth, previous=c, failure="Explicit redraw authorization")
still_valid = copy.deepcopy(redraw)
still_valid["redraw"]["eligible_pool"] = C["draws"][0]["eligible_pool"]
still_valid["redraw"]["refinements"] = {"45–54": "51–54"}
cli("E-unnecessary-redraw", still_valid, previous=c, failure="still eligible")
cli("E-existing-destination", all_plan, output=a, failure="File exists")
assert digest(a) == results["A-unrestricted"]["independently_hashed"]
assert c.read_bytes() == baseline
(work / "mechanical-results.json").write_text(
    json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, ensure_ascii=False, indent=2))
