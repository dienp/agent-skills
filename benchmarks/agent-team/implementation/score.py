"""Summarize recorded implementation trials without rerunning a model."""

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import median


def summarize(rows, rates):
    buckets = defaultdict(list)
    for row in rows:
        usage = row["usage"]
        times = row["times"]
        grades = row["quality"]
        size = row["size"]
        label = (size, row["split"])
        if len(usage) != size or usage[0]["actor"] != "lead":
            raise ValueError(f"Incorrect headcount in {row['key']}")
        cost = 0
        for agent in usage:
            i = 0 if agent["actor"] == "lead" else 2
            cost += agent["input"] * rates[i] + agent["output"] * rates[i + 1]
        checks = sum(g["count"] - len(g["fail"]) for g in grades["core"].values())
        tokens = [a["input"] + a["output"] for a in usage]
        buckets[label].append({
            "wall": times["wall"], "handoff": times["handoff"],
            "active": times["active"], "leader": tokens[0], "tokens": sum(tokens),
            "cost": cost / 1000, "checks": checks, "retries": row["retries"],
            "public": int(row["public_pass"]), "reference": int(grades["tests"]["reference_pass"]),
            "defects": len(grades["tests"]["detected"]),
        })

    for (n, split), trials in sorted(buckets.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        def middle(field):
            return median(t[field] for t in trials)

        def total(field):
            return sum(t[field] for t in trials)

        yield {
            "agents": n, "split": split, "runs": len(trials),
            "wall_seconds": round(middle("wall"), 2),
            "handoff_seconds": round(middle("handoff"), 2),
            "overlapped_seconds": round(middle("active"), 2),
            "illustrative_cost": round(middle("cost"), 4),
            "visible_tokens": middle("tokens"), "leader_tokens": middle("leader"),
            "public_passes": total("public"), "retry_count": total("retries"),
            "hidden_passes": total("checks"), "reference_passes": total("reference"),
            "regressions_detected": total("defects"),
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rates", nargs=4, type=float, default=[1, 4, 1, 4],
                        metavar=("LEAD_IN", "LEAD_OUT", "WORKER_IN", "WORKER_OUT"),
                        help="Illustrative prices per 1,000 tokens")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not all(math.isfinite(r) and r >= 0 for r in args.rates):
        parser.error("Rates must be finite and nonnegative")
    rows = json.loads(Path(__file__).with_name("observations.json").read_text())
    summary = list(summarize(rows, args.rates))
    if args.json:
        print(json.dumps(summary, indent=2))
        return
    print("Size Split    Runs   Median s    Units    Tokens     Lead     Checks   Defects")
    for s in summary:
        k = s["runs"]
        print(f"{s['agents']:4} {s['split']:7} {k:5d} {s['wall_seconds']:10.2f} "
              f"{s['illustrative_cost']:8.4f} {s['visible_tokens']:9g} {s['leader_tokens']:8g} "
              f"{s['hidden_passes']:6}/{k*200} {s['regressions_detected']:5}/{k*10}")


if __name__ == "__main__":
    main()
