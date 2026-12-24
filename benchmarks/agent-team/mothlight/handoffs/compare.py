"""Mothlight handoff comparison. Standard library only, with frozen prior scorers."""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("mothlight_three", HERE.parent / "duo" / "compare.py")
old = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(old)
score = old.score
RATES = old.RATES
ROSTERS = {**old.ROSTERS, "revised": ["lead", "sol"]}
COHORTS = {"planned": (0, 1), "fixed": (1, 2), "all": (0, 1, 2)}
PIN = ("99ff75810c1a84368ca815587b6c273122c5306f8fa62e786a699efe8d0ea052",
       "301d5f5f5ca416cd12b4a799d49de77b6d28a41db124e7964598956271e48c48")
METRICS = old.METRICS + ("lead_input", "lead_output", "reads", "core_reads")
EXTRA = ("before_check", "core_edits", "core_edit_tokens", "requests", "lead_contract",
         "sol_contract", "brief_out", "inspections", "meter_input", "worker_end", "post_worker",
         "initial_handoff", "agreement", "visible_agreement", "contract_assertions",
         "worker_fix_input", "worker_fix_output", "repair_elapsed", "worker_reads", "fix_dispatch",
         "worker_fix_cost", "worker_fix_edits", "worker_fix_reads", "checkpoints", "worker_core_edits",
         "repair_await", "repair_lead_actions", "test_output", "worker_start", "first_check")
CHECK = "At least six named powers across seeds"


def load():
    files = (score.DATA, HERE.parent / "duo" / "observations.json")
    assert tuple(sha256(p.read_bytes()).hexdigest() for p in files) == PIN
    controls = old.read_data()
    protocol = json.loads((HERE / "observations.json").read_bytes())
    return (*controls, protocol)


def design(data):
    base, pairs, extra = data
    controls = old.design(base, pairs)
    assert extra["format"] == 1 and extra["effort"] == base["effort"]
    assert extra["tokenizer"] == base["tokenizer"] and extra["task_sha256"] == base["task_sha256"]
    assert extra["common_files"] == {k: v for k, v in pairs["common_files"].items()
                                      if k not in ("instructions.md", "team/sol.md")}
    arms = {name: [runs[name] for runs in controls.values()] for name in old.ROSTERS}
    arms["revised"] = extra["runs"]
    assert [r["slot"] for r in extra["runs"]] == ["first", "second", "replication"]
    ref = arms["duo"][0]
    for name, builds in arms.items():
        for item in builds:
            assert item["arm"] == name
            assert [p["role"] for p in item["phases"][0]["participants"]] == ROSTERS[name]
            assert [p["name"] for p in item["phases"]] in (["build"], ["build", "review"])
            for version in ["first_files", "files"]:
                assert set(item[version]) == set(ref["files"])
                for f in ["index.html", "fx.js"]:
                    assert item[version][f] == ref["files"][f]
            assert set(item["quality"]) == {"first", "final"}
            for q in item["quality"].values():
                assert q["checks"].keys() == ref["quality"]["first"]["checks"].keys()
                assert len(q["checks"]) == 40 and len(q["runs"]) == 8
                assert {(r["layout"], r["seed"], r["policy"]) for r in q["runs"]} == {
                    (screen, i, "steer" if i else "stationary")
                    for screen in ("phone", "desktop") for i in (41, 307, 991, 0)}
    return arms


def overlap(events, start, end):
    """Wall time covered by any await command inside the given window."""
    elapsed = 0
    for a, b in sorted((e["offset"], e["end"]) for e in events if e["cmd"] == "await"):
        if b <= start or a >= end:
            continue
        elapsed += min(b, end) - max(start, a)
        start = max(start, b)
    return elapsed


def measure(item, rates, checkpoint, changes):
    # The previous scorer calls the two-person roster "duo".
    alias = {**item, "arm": "duo"} if item["arm"] == "revised" else item
    row = old.observation(alias, rates, checkpoint, changes)
    use = item["phases"][:1] if checkpoint == "first" else item["phases"]
    people = [p for phase in use for p in phase["participants"]]
    lead = [e for p in people if p["role"] == "lead" for e in p["events"]]
    sol = [e for p in people if p["role"] == "sol" for e in p["events"]]
    inspections = [e for e in lead if e["cmd"] == "inspect"]
    consumed = sum(e["sourceIn"] for e in inspections)
    for kind in ("reads", "core_reads"):
        row[kind] += consumed
    row["inspections"] = len(inspections)
    row["lead_input"] = row["roles"]["lead"]["input"]
    row["lead_output"] = row["roles"]["lead"]["output"]
    row["meter_input"] = sum(e.get("meterIn", 0) for e in lead)
    first = use[0]["participants"][0]["events"]
    start = min(e["offset"] for e in first if e["cmd"] == "check")
    row["first_check"] = start
    row["before_check"] = sum(e["in"] for e in first if e["cmd"] == "read"
                              and e["args"][0] == "core.js" and e["end"] < start)
    row["before_check"] += sum(e["sourceIn"] for e in first if e["cmd"] == "inspect" and e["end"] < start)
    edits = [e for e in lead if e["cmd"] in {"put", "patch", "edit"} and e["args"][0] == "core.js"
             and e.get("saved", True)]
    row["core_edits"] = len(edits)
    row["core_edit_tokens"] = sum(e["rewrite"]["outDelta"] if changes and "rewrite" in e else e["out"]
                                  for e in edits)
    row["requests"] = sum(e["cmd"] == "repair" and e["accepted"] for e in lead)
    for who, events in (("lead", lead), ("sol", sol)):
        row[who+"_contract"] = sum(e["in"] + e["out"] for e in events
                                   if e["cmd"] in {"verify", "agree", "amend", "issue"})
    row["brief_out"] = sum(e["out"] for e in lead if e["cmd"] == "brief")
    row["contract_assertions"] = next((e["assertions"] for e in reversed(lead)
                                       if e["cmd"] == "verify" and e["passed"]), 0)
    row["test_output"] = sum(e.get("testTokens", 0) for e in lead)
    row["agreement"] = next((e["end"] for e in sol if e["cmd"] == "agree" and e["accepted"]), 0)
    row["visible_agreement"] = next((e["end"] for e in first if e.get("ackShown")), 0)
    worker_events = use[0]["participants"][1]["events"] if sol else []
    row["worker_start"] = worker_events[0]["offset"] if worker_events else 0
    row["initial_handoff"] = next((e["end"] for e in worker_events if e["cmd"] == "done"), 0)
    row["worker_end"] = worker_events[-1]["end"] if sol else 0
    row["post_worker"] = use[0]["seconds"] - row["worker_end"] if sol else 0
    # Each request ends at the same worker's next submission. Wall time can
    # overlap the lead's work, so it is already counted once in the build.
    row.update(worker_fix_input=0, worker_fix_output=0, repair_elapsed=0, fix_dispatch=0,
               worker_fix_reads=0, worker_fix_edits=0, repair_await=0, repair_lead_actions=0)
    row["worker_reads"] = sum(e["in"] for e in sol if e["cmd"] == "read")
    row["worker_core_edits"] = sum(e["cmd"] in {"put", "patch", "edit"} and e.get("saved", True)
                                  for e in sol)
    row["checkpoints"] = sum("meter" in e for e in lead)
    for phase in use:
        participants = {p["role"]: p["events"] for p in phase["participants"]}
        for event in participants["lead"]:
            if event["cmd"] != "repair" or not event["accepted"]:
                continue
            seq = participants["sol"]
            resumed = next(e["offset"] for e in seq if e["cmd"] == "repair" and e["offset"] >= event["end"])
            submitted = next(e["end"] for e in seq if e["cmd"] == "done" and e["end"] > resumed)
            work = [e for e in seq if resumed <= e["offset"] and e["end"] <= submitted]
            row["repair_elapsed"] += submitted - event["offset"]
            row["repair_await"] += overlap(participants["lead"], event["offset"], submitted)
            row["repair_lead_actions"] += sum(event["end"] <= e["offset"] < submitted and
                                              e["cmd"] not in {"repair", "status", "budget", "await"}
                                              for e in participants["lead"])
            row["fix_dispatch"] += resumed - event["end"]
            row["worker_fix_input"] += sum(e["in"] for e in work)
            row["worker_fix_output"] += sum(e["rewrite"]["outDelta"] if changes and "rewrite" in e
                                             else e["out"] for e in work)
            row["worker_fix_reads"] += sum(e["in"] for e in work if e["cmd"] == "read")
            row["worker_fix_edits"] += sum(e.get("saved", False) for e in work)
    row["worker_fix_cost"] = score.price({"input":row["worker_fix_input"], "output":row["worker_fix_output"]},
                                         rates["sol"])
    q = item["quality"][checkpoint]
    row["boss_reached"] = sum("4" in r["waveTimes"] for r in q["runs"] if r["policy"] == "steer")
    row["restarts"] = sum(r["retry"] for r in q["runs"])
    row["other_checks"] = row["checks"] - int(q["checks"][CHECK])
    row["failures"] = [k for k, passed in q["checks"].items() if not passed]
    return row


def aggregate(rows):
    record = old.pool(rows)
    for key in ("lead_input", "lead_output", *EXTRA):
        record[key] = mean(r[key] for r in rows)
    for key in ("boss_reached", "restarts", "other_checks"):
        record[key] = sum(r[key] for r in rows)
    record["builds"] = len(rows)
    return record


def compare(bench, rates, cohort):
    chosen = {k: v if k != "revised" else [v[i] for i in COHORTS[cohort]] for k, v in bench.items()}
    means = {key: aggregate(rows) for key, rows in chosen.items()}
    revised, solo = means["revised"], means["solo"]
    deltas = {k: {m: score.percent(means[k][m], revised[m]) for m in METRICS} for k in old.ROSTERS}
    budget = solo["cost"] - revised["roles"]["lead"]["cost"]
    parity = score.price(revised["roles"]["sol"], rates["lead"])
    return dict(arms=means, change_percent=deltas, sol_budget=budget,
                sol_rate_fraction=budget / parity if parity else None,
                leader_target=solo["leader"] * 0.9, leader_target_met=revised["leader"] <= solo["leader"] * .9,
                faster_than_solo=revised["seconds"] < solo["seconds"])


def report(rates=RATES, checkpoint="final", changes=False, data=None):
    arms = design(data or load())
    bench = {name: [measure(game, rates, checkpoint, changes) for game in rows] for name, rows in arms.items()}
    return dict(checkpoint=checkpoint, changed_lines=changes, rates=rates, builds=bench,
                cohorts={name: compare(bench, rates, name) for name in COHORTS})


def display(key, row):
    print(f"{key:12} {row['seconds']:8.2f} {row['leader']:10,.1f} {row['total']:11,.1f}"
          f" {row['core_reads']:10,.1f} {row['cost']:9.3f} {row['checks']:3}/{row['possible']:<3}"
          f" {row['scripted_wins']:2}/{row['scripted_runs']:<2}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rates", type=score.rate, nargs=6, default=[1, 4, .4, 1.6, .15, .6],
                        metavar=("ASTRA_IN", "ASTRA_OUT", "SOL_IN", "SOL_OUT", "LUNA_IN", "LUNA_OUT"),
                        help="Illustrative prices per thousand visible tokens")
    parser.add_argument("--checkpoint", choices=("first", "final"), default="final")
    parser.add_argument("--changed-lines", action="store_true", help="Reprice changed lines of full replacements")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    prices = {k: args.rates[i*2:i*2+2] for i, k in enumerate(RATES)}
    data = report(prices, args.checkpoint, args.changed_lines)
    if args.json:
        print(json.dumps(data, indent=2, allow_nan=False))
        return
    print("Visible text, estimated cost units. Provider billing unknown.", prices)
    print(args.checkpoint, "changed lines" if args.changed_lines else "full transfers")
    print("Setup         Seconds     Leader   All text   Sim read      Cost Checks Wins")
    for k, rows in data["builds"].items():
        for i, row in enumerate(rows, 1):
            display(k+" "+str(i), row)
    print("Per-build means and pooled counts")
    for k in old.ROSTERS:
        display(k, data["cohorts"]["planned"]["arms"][k])
    for cohort, result in data["cohorts"].items():
        display(cohort, result["arms"]["revised"])
    for cohort, result in data["cohorts"].items():
        for name, change in result["change_percent"].items():
            print(cohort, "vs", name, ", ".join(k+" "+(f"{change[k]:+.1f}%" if change[k] is not None else "n/a")
                  for k in ["seconds", "cost", "leader", "total", "core_reads"]))
        print("Sol budget at break-even against solo", round(result["sol_budget"], 3))


if __name__ == "__main__":
    main()
