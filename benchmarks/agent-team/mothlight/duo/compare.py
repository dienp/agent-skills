"""Compare three Mothlight assignments using only the local, frozen observations."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("mothlight_score", HERE.parent / "score.py")
score = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(score)
RATES = {"lead": (1, 4), "sol": (.4, 1.6), "luna": (.15, .6)}
ROSTERS = {"solo": ["lead"], "duo": ["lead", "sol"], "team": ["lead", "sol", "luna"]}
SLOTS = ["primary", "reverse"]
METRICS = ("seconds", "cost", "leader", "total", "parity")
COUNTS = ("checks", "possible", "scripted_wins", "scripted_runs", "stationary_losses", "stationary_runs")


def read_data():
    baseline = score.DATA.read_bytes()
    extension = json.loads((HERE / "observations.json").read_bytes())
    assert hashlib.sha256(baseline).hexdigest() == extension["baseline_sha256"]
    return json.loads(baseline), extension


def design(baseline, extension):
    assert extension["format"] == 1 and baseline["format"] == 2
    assert baseline["effort"] == extension["effort"] == "high"
    assert baseline["tokenizer"] == extension["tokenizer"]
    assert baseline["task_sha256"] == extension["task_sha256"]
    assert hashlib.sha256((HERE.parent / "task.md").read_bytes()).hexdigest() == baseline["task_sha256"]
    assert [a["slot"] for a in extension["runs"]] == [p["id"] for p in baseline["pairs"]] == SLOTS
    arms = {}
    for prior, extra in zip(baseline["pairs"], extension["runs"]):
        original = {a["arm"]: a for a in prior["arms"]}
        assert set(original) == {"solo", "team"} and extra["arm"] == "duo"
        arms[prior["id"]] = {"solo": original["solo"], "duo": extra, "team": original["team"]}
    reference = arms["primary"]["solo"]
    controls = {(size, seed, "steer" if seed else "stationary")
                for size in ("phone", "desktop") for seed in (41, 307, 991, 0)}
    for group in arms.values():
        for name, arm in group.items():
            assert [r["role"] for r in arm["phases"][0]["participants"]] == ROSTERS[name]
            assert [p["name"] for p in arm["phases"]] in (["build"], ["build", "review"])
            for stage in ["first_files", "files"]:
                for f in ["index.html", "fx.js"]:
                    assert arm[stage][f] == reference["files"][f]
            for q in arm["quality"].values():
                assert q["checks"].keys() == reference["quality"]["first"]["checks"].keys()
                assert len(q["checks"]) == 40 and len(q["runs"]) == 8
                assert {(r["layout"], r["seed"], r["policy"]) for r in q["runs"]} == controls
    return arms


def observation(arm, rates, checkpoint, changes):
    row = score.summarize(arm, rates, checkpoint, changes)
    assert list(row["roles"]) == ROSTERS[arm["arm"]]
    controls = [r for r in arm["quality"][checkpoint]["runs"] if r["policy"] == "stationary"]
    row["stationary_runs"] = len(controls)
    row["stationary_losses"] = sum(r["end"] == "lost" for r in controls)
    row["reads"] = row["reports_seen"] = row["repeat_status"] = row["status_input"] = 0
    row["core_reads"] = row["ui_reads"] = 0
    roles = arm["phases"][0]["participants"]
    drafts = {}
    for role in roles:
        for e in role["events"]:
            if e["cmd"] == "put":
                key = e["args"][0]
                drafts[key] = min(drafts.get(key, e["end"]), e["end"])
    assert set(drafts) == {"art.js", "ui.js", "core.js", "main.js"}
    row["draft"] = max(drafts.values())
    row["after_draft"] = row["seconds"] - row["draft"]
    for phase in arm["phases"]:
        if checkpoint == "first" and phase["name"] != "build":
            continue
        seen = set()
        for e in phase["participants"][0]["events"]:
            if e["cmd"] == "read":
                row["reads"] += e["in"]
                if e["args"][0] == "core.js":
                    row["core_reads"] += e["in"]
                if e["args"][0] == "ui.js":
                    row["ui_reads"] += e["in"]
            if "statusId" in e:
                row["status_input"] += e["in"]
                row["reports_seen"] += len(e.get("reports", {}))
                if e["statusId"] in seen:
                    row["repeat_status"] += e["in"]
                seen.add(e["statusId"])
    return row


def pool(rows):
    """Mean per build with pooled counts of checks and scripted runs."""
    avg = METRICS + ("input", "output", "reads", "core_reads", "ui_reads", "status_input", "reports_seen",
                     "repeat_status", "draft", "after_draft")
    record = {k: mean(row[k] for row in rows) for k in avg}
    record.update({k: sum(row[k] for row in rows) for k in COUNTS})
    record["roles"] = {
        role: {k: mean(row["roles"][role][k] for row in rows) for k in ("input", "output", "total", "cost")}
        for role in rows[0]["roles"]
    }
    return record


def compare(rows, rates):
    duo = rows["duo"]
    changes = {
        base: {k: score.percent(rows[base][k], duo[k]) for k in METRICS}
        for base in ("solo", "team")
    }
    budget = rows["solo"]["cost"] - duo["roles"]["lead"]["cost"]
    sol_at_parity = score.price(duo["roles"]["sol"], rates["lead"])
    return dict(arms=rows, duo_change_percent=changes, sol_budget=budget,
                sol_fraction_at_break_even=budget / sol_at_parity if sol_at_parity else None)


def report(rates=RATES, checkpoint="final", changes=False, data=None):
    groups = design(*(data or read_data()))
    trials = {k: compare({name: observation(arm, rates, checkpoint, changes) for name, arm in arms.items()}, rates)
              for k, arms in groups.items()}
    pooled = compare({k: pool([t["arms"][k] for t in trials.values()]) for k in ROSTERS}, rates)
    return dict(checkpoint=checkpoint, changed_lines=changes, rates=rates, trials=trials, mean=pooled)


def display(name, result):
    print(f"\n{name}")
    print(f"{'Setup':<6} {'Seconds':>8} {'Leader':>10} {'All tokens':>11} {'Cost':>10} {'Parity':>10} "
          f"{'Checks':>8} {'Wins':>7}")
    for k, row in result["arms"].items():
        checks = f"{row['checks']}/{row['possible']}"
        wins = f"{row['scripted_wins']}/{row['scripted_runs']}"
        print(f"{k:<6} {row['seconds']:>8.2f} {row['leader']:>10,.1f} {row['total']:>11,.1f} "
              f"{row['cost']:>10.3f} {row['parity']:>10.3f} {checks:>8} {wins:>7}")
    for setup, deltas in result["duo_change_percent"].items():
        print("Duo vs", setup, ", ".join(f"{k} {n:+.1f}%" if n is not None else f"{k} undefined"
                                         for k, n in deltas.items()))
    fraction = result["sol_fraction_at_break_even"]
    if fraction is None:
        print("Relative Sol price is undefined at zero parity cost.")
    elif fraction < 0:
        print("The duo lead alone costs more than solo.")
    else:
        print(f"Break-even Sol rate relative to Astra, against solo {fraction:.2%}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rates", type=score.rate, nargs=6, default=[1, 4, .4, 1.6, .15, .6],
                        metavar=("ASTRA_IN", "ASTRA_OUT", "SOL_IN", "SOL_OUT", "LUNA_IN", "LUNA_OUT"),
                        help="Per 1,000 visible text tokens. Default rates are illustrative.")
    parser.add_argument("--checkpoint", choices=["first", "final"], default="final")
    parser.add_argument("--changed-lines", action="store_true", help="Count only changed lines on full rewrites.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    rates = {role: args.rates[2*i:2*i+2] for i, role in enumerate(RATES)}
    result = report(rates, args.checkpoint, args.changed_lines)
    if args.json:
        print(json.dumps(result, indent=2, allow_nan=False))
        return
    print("Visible text only. Actual billing unknown. Input and output rates per 1,000 tokens", rates)
    print("Checkpoint", args.checkpoint, "·", "Changed lines" if args.changed_lines else "Whole transfers")
    for label, sample in result["trials"].items():
        display(label.capitalize(), sample)
    display("Average per build with checks and wins pooled", result["mean"])


if __name__ == "__main__":
    main()
