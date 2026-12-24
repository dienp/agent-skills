"""Post hoc cost of the shorter accepted edit for each whole-file replacement."""
import argparse
from collections import defaultdict
import copy
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("handoff_comparison", HERE / "compare.py")
study = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(study)


def alternatives(data, records):
    """Substitute only the output charged in the sensitivity calculation."""
    trial = copy.deepcopy(data)
    games = study.design(trial)
    index = defaultdict(list)
    for entry in records:
        index[entry["setup"], entry["build"]].append(entry)
    used = 0
    for name, group in games.items():
        for i, game in enumerate(group, 1):
            source = index[name, i]
            events = []
            for phase in game["phases"]:
                edits = [(p["role"], e) for p in phase["participants"] for e in p["events"] if "rewrite" in e]
                events.extend(sorted(edits, key=lambda pair: pair[1]["offset"]))
            assert len(source) == len(events)
            for j, (record, (role, event)) in enumerate(zip(source, events), 1):
                assert record["case"] == f"{name}-{i}-{j:02}"
                assert record["role"] == role and record["file"] == event["args"][0]
                assert record["original"] == event["out"]
                assert record["changed"] == event["rewrite"]["outDelta"]
                assert record["patch"] >= 0 and record["used"] == min(record["original"], record["patch"])
                event["rewrite"]["outDelta"] = record["used"]
                used += 1
    assert used == len(records)
    return trial


def report(rates=study.RATES, data=None, records=None):
    if records is None:
        records = json.loads((HERE / "replacements.json").read_bytes())
    scenario = alternatives(data or study.load(), records)
    result = study.report(rates, changes=True, data=scenario)
    result["changed_lines"] = False
    result["replay"] = "Shorter of verified literal patch or original replacement"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rates", type=study.score.rate, nargs=6, default=[1, 4, .4, 1.6, .15, .6],
                        metavar=("ASTRA_IN", "ASTRA_OUT", "SOL_IN", "SOL_OUT", "LUNA_IN", "LUNA_OUT"))
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    data = report({k:args.rates[2*i:2*i+2] for i, k in enumerate(study.RATES)})
    if args.json:
        print(json.dumps(data, indent=2, allow_nan=False))
        return
    print(data["replay"] + ". Post hoc only. No time savings assumed.")
    print("Setup         Seconds     Leader   All text   Sim read      Cost Checks Wins")
    for k, r in data["cohorts"]["planned"]["arms"].items():
        study.display(k, r)
    for k in ["fixed", "all"]:
        study.display(k, data["cohorts"][k]["arms"]["revised"])


if __name__ == "__main__":
    main()
