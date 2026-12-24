"""Reprice the paired Mothlight trials with no network or dependencies."""
import argparse
import json
import math
from pathlib import Path

DATA = Path(__file__).with_name("observations.json")
MODELS = {"lead": "gpt-6.3-astra", "sol": "gpt-6.2-sol", "luna": "gpt-6-luna"}


def rate(value):
    n = float(value)
    if not math.isfinite(n) or n < 0:
        raise argparse.ArgumentTypeError("Provide a finite, nonnegative rate.")
    return n


def percent(a, b):
    return 100 * (b / a - 1) if a else None


def price(usage, rates):
    return (usage["input"] * rates[0] + usage["output"] * rates[1]) / 1000


def summarize(arm, rates, checkpoint, changes_only):
    roles = {}
    phases = {}
    for phase in arm["phases"]:
        if checkpoint == "first" and phase["name"] != "build":
            continue
        duration = phase["seconds"]
        participants = phase["participants"]
        assert participants[0]["role"] == "lead" and duration > 0
        assert participants[0]["events"][-1]["end"] == duration
        for p in participants:
            role = p["role"]
            assert MODELS[role] == p["model"]
            assert p["events"][-1]["cmd"] == "done"
            assert all(0 <= e["offset"] <= e["end"] <= duration for e in p["events"])
            usage = roles.setdefault(role, dict(input=0, output=0))
            for key, short in (("input", "in"), ("output", "out")):
                assert p[key] == sum(e[short] for e in p["events"])
                usage[key] += p[key]
            if changes_only:
                for e in p["events"]:
                    if "rewrite" in e:
                        assert e["cmd"] == "put"
                        usage["output"] += e["rewrite"]["outDelta"] - e["out"]
        phases[phase["name"]] = duration
    for role, r in roles.items():
        r["total"] = r["input"] + r["output"]
        r["cost"] = price(r, rates[role])
    total = {k: sum(x[k] for x in roles.values()) for k in ("input", "output", "total", "cost")}
    quality = arm["quality"][checkpoint]
    checks = quality["checks"]
    assert len(checks) == len(set(checks))
    assert all(type(x) is bool for x in checks.values())
    runs = [r for r in quality["runs"] if r["policy"] == "steer"]
    return dict(phases=phases, seconds=sum(phases.values()), roles=roles,
                leader=roles["lead"]["total"], **total, parity=price(total, rates["lead"]),
                checks=sum(checks.values()), possible=len(checks),
                scripted_wins=sum(r["end"] == "won" for r in runs), scripted_runs=len(runs))


def evaluate(data, rates, checkpoint, changes_only):
    rows = {a["arm"]: summarize(a, rates, checkpoint, changes_only) for a in data["arms"]}
    a, b = rows["solo"], rows["team"]
    assert set(a["roles"]) == {"lead"} and set(b["roles"]) == set(MODELS)
    q = [r["quality"][checkpoint] for r in data["arms"]]
    assert q[0]["checks"].keys() == q[1]["checks"].keys()
    runs = [[(r["layout"], r["seed"], r["policy"]) for r in e["runs"]] for e in q]
    assert runs[0] == runs[1] and len(runs[0]) == 8
    return compare(rows, rates)


def display(result):
    print(f"{'Arm':6} {'Seconds':>9} {'Checks':>8} {'Bot wins':>9} {'Leader':>10} {'Total':>10} {'Units':>10} {'Parity':>10}")
    for name in ("solo", "team"):
        r = result[name]
        checks = f"{r['checks']}/{r['possible']}"
        wins = f"{r['scripted_wins']}/{r['scripted_runs']}"
        print(f"{name:6} {r['seconds']:9.2f} {checks:>8} {wins:>9} {r['leader']:10,} "
              f"{r['total']:10,} {r['cost']:10.3f} {r['parity']:10.3f}")
        for key, role in r["roles"].items():
            print(f"  {key:6} {role['input']:>7,} in {role['output']:>7,} out {role['cost']:>9.3f} units")
    print("Team change against solo")
    for k, change in result["change_percent"].items():
        print(k, "undefined" if change is None else f"{change:+.1f}%")
    fraction = result["common_worker_fraction_at_break_even"]
    if fraction is not None:
        if fraction < 0:
            print("The team lead alone exceeds the solo cost at these lead rates.")
        else:
            print(f"Break-even common worker price relative to lead rates {fraction:.2%}")


def combined(results, rates):
    """Compute mean effort per build and pooled check totals on matched pairs."""
    summary = {}
    for arm in ("solo", "team"):
        rows = [x[arm] for x in results]
        n = len(rows)
        mean = {k: sum(r[k] for r in rows) / n for k in
                ("input", "output", "total", "leader", "seconds", "cost", "parity")}
        totals = {k: sum(r[k] for r in rows) for k in
                  ("checks", "possible", "scripted_wins", "scripted_runs")}
        roles = {role: {k: sum(r["roles"][role][k] for r in rows) / n
                        for k in ("input", "output", "total", "cost")} for role in rows[0]["roles"]}
        summary[arm] = dict(**mean, **totals, roles=roles)
    return compare(summary, rates)


def compare(rows, rates):
    a, b = rows["solo"], rows["team"]
    workers = sum(price(b["roles"][r], rates["lead"]) for r in ("sol", "luna"))
    allowance = a["cost"] - b["roles"]["lead"]["cost"]
    return dict(**rows, change_percent={k: percent(a[k], b[k]) for k in
                ("seconds", "cost", "leader", "total", "parity")},
                worker_budget_at_break_even=allowance,
                common_worker_fraction_at_break_even=allowance/workers if workers else None)


def report(data, rates, checkpoint, changes_only=False):
    assert data["format"] == 2 and data["effort"] == "high"
    assert [a["order"] for a in data["pairs"]] == [["solo", "team"], ["team", "solo"]]
    pairs = {a["id"]: evaluate(a, rates, checkpoint, changes_only) for a in data["pairs"]}
    assert list(pairs) == ["primary", "reverse"]
    return dict(checkpoint=checkpoint, changes_only=changes_only, rates=rates, pairs=pairs,
                mean=combined(list(pairs.values()), rates))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rates", nargs=6, type=rate, default=[1, 4, .4, 1.6, .15, .6],
                        metavar=("A_IN", "A_OUT", "S_IN", "S_OUT", "L_IN", "L_OUT"),
                        help="Per 1,000 tokens for Astra, Sol and Luna. Illustrative by default.")
    parser.add_argument("--checkpoint", choices=("first", "final"), default="final")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--changed-lines", action="store_true",
                        help="On full rewrites only, count the command plus changed lines.")
    args = parser.parse_args()
    rates = dict(zip(MODELS, [args.rates[i:i+2] for i in (0, 2, 4)]))
    result = report(json.loads(DATA.read_text(encoding="utf-8")), rates, args.checkpoint, args.changed_lines)
    if args.json:
        print(json.dumps(result, indent=2, allow_nan=False))
    else:
        print("Stage", args.checkpoint)
        print("Rewrite accounting", "changed lines only" if args.changed_lines else "whole transfers")
        print("Rates per thousand input and output tokens", rates)
        for name, result_pair in result["pairs"].items():
            print()
            print(name.capitalize(), "pair")
            display(result_pair)
        print()
        print("Mean per build, with counts pooled across both pairs")
        display(result["mean"])
        print("Actual bill unknown. The user judges gameplay.")


if __name__ == "__main__":
    main()
