"""Price the separate same-defect exercises. Never pool them with full builds."""
import argparse
import json
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    import compare
else:
    import importlib.util
    spec = importlib.util.spec_from_file_location("handoff_comparison", HERE / "compare.py")
    compare = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(compare)
score = compare.score


def summarize(path, rates, original):
    lead, worker = path["lead"], path["sol"]
    gate = path["accept"]
    events = path["events"]
    total_in = sum(e["in"] for e in events)
    total_out = sum(e["out"] for e in events)
    role = worker if gate else lead
    assert (total_in, total_out) == (role["input"], role["output"])
    assert events[0]["cmd"] == "intro" and events[-1]["cmd"] == "done"
    assert path["work"] == events[-1]["end"]
    if gate:
        assert gate["issue_in"] + gate["report_in"] + gate["verify_in"] == lead["input"]
        assert gate["route_out"] + gate["verify_out"] == lead["output"]
    else:
        assert sum(worker.values()) == 0
    test, contract = path["verification"]
    assert test["passed"] and contract["passed"] and test["dash"] and not test["errors"]
    exact = original == path["final_sha256"]
    assert exact == (not path["diff"])
    return dict(restored=int(exact), protection=test["trace"]["protection"], work=path["work"], seconds=path["work"] + (gate["seconds"] if gate else 0),
                cost=score.price(lead, rates["lead"]) + score.price(worker, rates["sol"]),
                leader=sum(lead.values()), worker=sum(worker.values()),
                total=sum(lead.values()) + sum(worker.values()), edits=path["edits"],
                checks=40-len(path["failures"]), possible=40)


def report(rates=compare.RATES):
    data = json.loads((HERE / "repairs.json").read_bytes())
    assert list(data) == ["first", "second", "replication"]
    rows = {build: {name: summarize(r, rates, info["injection"]["pristine"]) for name, r in info["paths"].items()}
            for build, info in data.items()}
    result = {who: {key: (sum if key in ["checks", "possible", "restored"] else mean)(r[who][key] for r in rows.values())
                    for key in rows["first"][who]} for who in ("lead", "sol")}
    for summary in result.values():
        del summary["protection"]  # different designs, no shared target duration
    delta = {key: score.percent(result["lead"][key], result["sol"][key])
             for key in ("work", "seconds", "cost", "leader", "total")}
    return dict(builds=rows, mean=result, delegated_change_percent=delta)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rates", type=score.rate, nargs=4, default=[1, 4, .4, 1.6],
                        metavar=("ASTRA_IN", "ASTRA_OUT", "SOL_IN", "SOL_OUT"))
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    data = report({"lead":args.rates[:2], "sol":args.rates[2:]})
    if args.json:
        print(json.dumps(data, indent=2, allow_nan=False))
        return
    print("Disposable repair copies. Sol includes fixed relay and automatic acceptance.")
    print("Build          Fixer     Work  With gate   Lead     All     Cost  Checks  Exact")
    for key, arms in {**data["builds"], "mean": data["mean"]}.items():
        for name, obs in arms.items():
            print(f"{key:14} {name:6} {obs['work']:7.2f} {obs['seconds']:10.2f}"
                  f" {obs['leader']:6.1f} {obs['total']:7.1f} {obs['cost']:8.3f}"
                  f"  {obs['checks']}/{obs['possible']}  {obs['restored']}/{len(data['builds']) if key=='mean' else 1}")


if __name__ == "__main__":
    main()
