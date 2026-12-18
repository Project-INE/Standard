"""INE Standard v2.0 draw engine. Plans supply all semantic/authorization decisions."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import secrets

VERSION = "2.0"
MECHANISM = "Python secrets.randbelow(len(eligible_pool)) per delegated dimension"
POOL_LINES = """genre: Contemporary fiction; historical fiction; fantasy; science fiction; mystery; thriller; horror; comedy; adventure; family saga; political drama; romance; literary fiction; Western; survival fiction; mythic fiction
context: Classical antiquity; medieval-era society; early modern society; early industrial society; contemporary society; near future; distant future; postindustrial society; original or nonhistorical civilization
culture: Mediterranean-inspired; Northern European-inspired; Eastern European-inspired; West Asian-inspired; Central Asian-inspired; South Asian-inspired; East Asian-inspired; Southeast Asian-inspired; African-inspired; Latin American-inspired; Pacific-inspired; North American-inspired; original culture
environment: Metropolis; small town; agricultural countryside; mountains; forest; grasslands; desert; coastal region; river basin; island; remote wilderness; industrial district; subterranean setting; extraterrestrial habitat
protagonist_identity: Man; woman
adult_age: 18–24; 25–34; 35–44; 45–54; 55–64; 65 or older
personal_circumstances: Established routine; new responsibilities; recent relocation; recovery from a setback; newfound independence; return to familiar circumstances; preparation for a major undertaking; transitional stage of life
social_environment: Living alone; household or family; close community; unfamiliar community; temporary association; workplace or institution; travelling company; dispersed social connections
opening_activity: Routine work; personal errand; meal preparation; celebration; conversation; recreation; competition; performance; travel; rest; learning; practical problem-solving; exploration; caring for another
source_of_change: Ordinary routine changes; another character's decision; new opportunity; conflicting interests; developing relationship; practical disruption; unexpected discovery; changing social conditions; natural event; no immediate disruption
narrative_person: First; second; third
narrative_tense: Past; present
narrative_voice: Direct and energetic; lyrical and contemplative; warm and humorous; formal and measured; sparse and restrained; rich and immersive; intimate and conversational; witty and satirical"""
POOLS = {key: values.split("; ") for key, values in
         (line.split(": ", 1) for line in POOL_LINES.splitlines())}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pairs(items):
    result = dict(items)
    require(len(result) == len(items), "Duplicate JSON object key")
    return result


def parse(raw):
    return json.loads(raw.decode("utf-8-sig"), object_pairs_hook=pairs)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def text(value):
    return isinstance(value, str) and bool(value.strip())


def identifier(value):
    return isinstance(value, str) and re.fullmatch(r"[a-z][a-z0-9]*(?:_[a-z0-9]+)*", value)


def shape(obj, required, allowed=()):
    require(isinstance(obj, dict) and set(required) <= obj.keys()
            and obj.keys() <= set(required) | set(allowed), "Invalid fields")


def sequence(values):
    require(isinstance(values, list), "Expected an array")
    return values


def pool(values):
    require(isinstance(values, list) and values and all(map(text, values))
            and len(set(values)) == len(values), "Pool must contain unique, nonblank strings")
    return values


def classification(entries, field):
    for entry in sequence(entries):
        shape(entry, ("dimension", field))
        require(identifier(entry["dimension"]) and text(entry[field]), "Invalid classification")
    dimensions = [entry["dimension"] for entry in entries]
    require(len(set(dimensions)) == len(dimensions), "Repeated classification")
    return set(dimensions)


def coverage(fixed, omitted, delegated):
    require(not (fixed & omitted or fixed & delegated or omitted & delegated),
            "Overlapping classifications")
    require(set(POOLS) <= (fixed | omitted | delegated), "Missing standard dimension")


def age_bounds(value):
    finite = re.fullmatch(r"(\d+)(?:[–-](\d+))?", value)
    if finite:
        low, high = int(finite[1]), int(finite[2] or finite[1])
        require(18 <= low <= high, "Invalid adult age range")
        return low, high
    open_end = re.fullmatch(r"(\d+) or older", value)
    require(open_end and int(open_end[1]) >= 18, "Invalid adult age range")
    return int(open_end[1]), float("inf")


def prepare(entry, *, revision=False):
    optional = ("eligible_pool", "reason", "refinements", "alternative_pool",
                "alternative_pool_authorization")
    mandatory = ("dimension", "original_draw_index", "authorization", "reason") if revision else ("dimension",)
    shape(entry, mandatory, optional)
    name = entry["dimension"]
    require(identifier(name), "Invalid dimension identifier")
    alternate = "alternative_pool" in entry
    require(alternate == ("alternative_pool_authorization" in entry),
            "An alternative pool requires explicit authorization")
    if alternate:
        require(text(entry["alternative_pool_authorization"]), "Blank alternative authorization")
    else:
        require(name in POOLS, "A nonstandard dimension requires an authorized alternative pool")
    original = POOLS.get(name)
    base = pool(entry["alternative_pool"]) if alternate else original
    filters = []
    if alternate and base != original:
        filters.append({"dimension": name, "original_pool": original or base, "eligible_pool": base,
                        "reason": entry["alternative_pool_authorization"]})
    replacements = entry.get("refinements", {})
    require(isinstance(replacements, dict) and replacements.keys() <= set(base)
            and all(map(text, replacements.values())), "Invalid option refinements")
    if name == "adult_age":
        for value in base:
            age_bounds(value)
        for old, new in replacements.items():
            old_low, old_high = age_bounds(old)
            new_low, new_high = age_bounds(new)
            require(old_low <= new_low <= new_high <= old_high, "Age refinement broadens the range")
    effective = pool([replacements.get(value, value) for value in base])
    eligible = pool(entry.get("eligible_pool", effective))
    require(eligible == [value for value in effective if value in eligible],
            "Eligible options must retain prepared order and membership")
    require(set(replacements.values()) <= set(eligible), "Refinement not used in eligible pool")
    if eligible != base or "reason" in entry:
        require(text(entry.get("reason")), "A restriction or interpretation needs a reason")
        filters.append({"dimension": name, "original_pool": base, "eligible_pool": eligible,
                        "reason": entry["reason"]})
    return name, eligible, filters


def validated_latest(receipt):
    shape(receipt, ("schema_version", "engine_version", "receipt_revision",
                    "previous_receipt_sha256", "mechanism", "fixed_fields",
                    "omitted_fields", "draws", "filters", "redraws"))
    number = receipt["receipt_revision"]
    previous = receipt["previous_receipt_sha256"]
    require(receipt["schema_version"] == "2.0" and receipt["engine_version"] == VERSION
            and receipt["mechanism"] == MECHANISM and type(number) is int and number >= 1
            and (previous is None if number == 1 else
                 isinstance(previous, str) and re.fullmatch(r"[0-9a-f]{64}", previous)),
            "Invalid predecessor metadata")
    fixed = classification(receipt["fixed_fields"], "value")
    omitted = classification(receipt["omitted_fields"], "reason")
    draws = sequence(receipt["draws"])
    redraws = sequence(receipt["redraws"])
    require(bool(draws) and len(redraws) == number - 1, "Invalid revision lineage")
    initial_count = len(draws) - len(redraws)
    require(initial_count > 0, "No initial draw records")
    latest = {}
    for index, draw in enumerate(draws):
        shape(draw, ("dimension", "eligible_pool", "selected_index", "selected_value"))
        name, values, selected = draw["dimension"], pool(draw["eligible_pool"]), draw["selected_index"]
        require(identifier(name) and type(selected) is int and 0 <= selected < len(values)
                and draw["selected_value"] == values[selected], "Invalid indexed draw")
        if index < initial_count:
            require(name not in latest, "Duplicate initial draw")
        else:
            record = redraws[index - initial_count]
            shape(record, ("dimension", "original_draw_index", "replacement_draw_index", "reason"))
            original, replacement = record["original_draw_index"], record["replacement_draw_index"]
            require(record["dimension"] == name and type(original) is int and type(replacement) is int
                    and name in latest and original == latest[name] and replacement == index
                    and text(record["reason"]) and draws[original]["selected_value"] not in values,
                    "Invalid redraw reference or history")
        latest[name] = index
    coverage(fixed, omitted, set(latest))
    last_filters = {}
    for record in sequence(receipt["filters"]):
        shape(record, ("dimension", "original_pool", "eligible_pool", "reason"))
        name = record["dimension"]
        require(identifier(name) and name in latest and text(record["reason"]), "Invalid filter")
        pool(record["original_pool"])
        last_filters[name] = pool(record["eligible_pool"])
    for name, index in latest.items():
        values = draws[index]["eligible_pool"]
        require(values == last_filters.get(name, POOLS.get(name)), "Draw pool lacks matching history")
    return latest


def run(plan, output, previous_path=None, expected_digest=None):
    if previous_path is None:
        shape(plan, ("fixed_fields", "omitted_fields", "draws"))
        fixed = classification(plan["fixed_fields"], "value")
        omitted = classification(plan["omitted_fields"], "reason")
        prepared = [prepare(entry) for entry in sequence(plan["draws"])]
        names = {name for name, _, _ in prepared}
        require(prepared and len(names) == len(prepared), "Missing or duplicate draw")
        coverage(fixed, omitted, names)
        receipt = {"schema_version": "2.0", "engine_version": VERSION, "receipt_revision": 1,
                   "previous_receipt_sha256": None, "mechanism": MECHANISM,
                   "fixed_fields": plan["fixed_fields"], "omitted_fields": plan["omitted_fields"],
                   "draws": [], "filters": [], "redraws": []}
    else:
        shape(plan, ("redraw",))
        raw = previous_path.read_bytes()
        prior_digest = digest(raw)
        require(prior_digest == expected_digest, "Predecessor SHA-256 mismatch")
        receipt = parse(raw)
        latest = validated_latest(receipt)
        entry = plan["redraw"]
        name, values, filters = prepare(entry, revision=True)
        original = entry["original_draw_index"]
        require(type(original) is int and name in latest and original == latest[name],
                "Redraw must target the latest draw for an already delegated dimension")
        require(text(entry["authorization"]), "Explicit redraw authorization required")
        require(receipt["draws"][original]["selected_value"] not in values,
                "Prior selection is still eligible; redraw is not necessary")
        receipt["redraws"].append({"dimension": name, "original_draw_index": original,
                                   "replacement_draw_index": len(receipt["draws"]),
                                   "reason": entry["reason"] + " Authorization: " + entry["authorization"]})
        receipt["receipt_revision"] += 1
        receipt["previous_receipt_sha256"] = prior_digest
        prepared = [(name, values, filters)]

    first = len(receipt["draws"])
    with output.open("xb") as file:
        for name, values, filters in prepared:
            index = secrets.randbelow(len(values))
            receipt["filters"].extend(filters)
            receipt["draws"].append({"dimension": name, "eligible_pool": values,
                                     "selected_index": index, "selected_value": values[index]})
        validated_latest(receipt)
        file.write((json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    raw = output.read_bytes()
    return {"filename": output.name, "sha256": digest(raw),
            "mechanism": MECHANISM, "receipt_revision": receipt["receipt_revision"],
            "draws": [[d["dimension"], d["selected_index"], d["selected_value"]]
                      for d in receipt["draws"][first:]]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--previous-sha256")
    args = parser.parse_args()
    if bool(args.previous) != bool(args.previous_sha256):
        parser.error("--previous and --previous-sha256 must be supplied together")
    try:
        summary = run(parse(args.plan.read_bytes()), args.output, args.previous, args.previous_sha256)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Draw rejected: {error}\n")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
