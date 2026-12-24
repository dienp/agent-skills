"""Summarize matched, independently graded Standard and Fleet trials."""

import argparse
import json
from math import isfinite
from pathlib import Path
from statistics import median

MODES = ("standard", "fleet")


def validate(run, mode):
    if not isinstance(run, dict) or type(run.get("passed")) is not bool:
        raise ValueError("Each run needs a boolean passed verdict")
    seconds = run.get("seconds")
    if type(seconds) not in (int, float) or not isfinite(seconds) or seconds <= 0:
        raise ValueError("Expected finite positive elapsed seconds")
    for field in ("leader_in", "leader_out", "peak", "workers"):
        if field in run and field.startswith("leader_") and run[field] is None:
            continue
        if type(run.get(field)) is not int or run[field] < 0:
            raise ValueError(f"Invalid {field}")
    if run["peak"] > run["workers"] or bool(run["peak"]) != bool(run["workers"]):
        raise ValueError("Peak and distinct worker counts disagree")
    if mode == "fleet" and run["peak"] > 16:
        raise ValueError("Fleet exceeded 16 simultaneous subagents")


def spread(values):
    if None in values:
        return None
    return {"median": median(values), "min": min(values), "max": max(values)}


def compare(pairs):
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("Supply a nonempty array of matched trials")
    results = {"pairs": len(pairs)}
    for pair in pairs:
        if not isinstance(pair, dict) or not all(mode in pair for mode in MODES):
            raise ValueError("Each pair needs both standard and fleet runs")
        for mode in MODES:
            validate(pair[mode], mode)

    for mode in MODES:
        runs = [pair[mode] for pair in pairs]
        summary = {"passed": sum(run["passed"] for run in runs)}
        for field in ("seconds", "leader_in", "leader_out", "peak", "workers"):
            summary[field] = spread([run[field] for run in runs])
        summary["leader_total"] = spread([
            None if run["leader_in"] is None or run["leader_out"] is None
            else run["leader_in"] + run["leader_out"] for run in runs
        ])
        results[mode] = summary

    passed = all(results[mode]["passed"] == len(pairs) for mode in MODES)
    results["fleet_time_saved_pct"] = spread([
        100 * (1 - pair["fleet"]["seconds"] / pair["standard"]["seconds"])
        for pair in pairs
    ]) if passed else None
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(json.loads(args.runs.read_text(encoding="utf-8-sig"))),
                         indent=2, allow_nan=False))
    except (ValueError, OSError) as error:
        parser.error(str(error))
