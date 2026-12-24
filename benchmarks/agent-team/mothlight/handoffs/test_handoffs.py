"""Regression tests for the frozen four-way handoff comparison."""
import copy
import csv
from hashlib import sha256
import importlib.util
import json
import math
from pathlib import Path
from statistics import mean, median
import unittest

HERE = Path(__file__).resolve().parent


def module(key):
    spec = importlib.util.spec_from_file_location("handoff_" + key, HERE / (key + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


study = module("compare")
repairs = module("repairs")


def read_json(name):
    return json.loads((HERE / name).read_bytes())


def read_rows(name):
    with (HERE / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


class WorkflowStudy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = study.load()
        cls.games = study.design(cls.data)
        cls.reports = {(which, adjusted): study.report(checkpoint=which, changes=adjusted, data=cls.data)
                       for which in ("first", "final") for adjusted in (True, False)}
        cls.full = cls.reports["final", False]
        cls.adjusted = cls.reports["final", True]

    def test_earlier_six_games_match_the_two_published_scorers(self):
        for (stage, changed), report in self.reports.items():
            prior = study.old.report(checkpoint=stage, changes=changed, data=self.data[:2])
            for roster in study.old.ROSTERS:
                for i, slot in enumerate(study.old.SLOTS):
                    a = prior["trials"][slot]["arms"][roster]
                    b = report["builds"][roster][i]
                    for k in (*study.old.METRICS, *study.old.COUNTS, "roles", "core_reads", "reads"):
                        self.assertEqual(a[k], b[k])
                for c in study.COHORTS:
                    new = report["cohorts"][c]["arms"][roster]
                    for k in (*study.old.METRICS, *study.old.COUNTS, "roles"):
                        self.assertEqual(prior["mean"]["arms"][roster][k], new[k])

    def test_published_plan_and_amendment(self):
        for name in ("plan.md", "amendment.md"):
            self.assertEqual(sha256((HERE / name).read_bytes()).hexdigest(),
                             self.data[2]["protocol_files"][name])

    def test_same_task_starter_and_grader(self):
        self.assertEqual(self.data[2]["task_sha256"], sha256((HERE.parent / "task.md").read_bytes()).hexdigest())
        self.assertEqual(self.data[2]["baseline_commit"], "682802ef5e17c484a353746c80b47ad212e97ed5")
        for f in ("task.md", "standard/index.html", "standard/fx.js", "extended.cjs", "judge.cjs",
                  "layout.cjs", "play.cjs", "public.cjs"):
            self.assertEqual(self.data[1]["common_files"][f], self.data[2]["common_files"][f])
        self.assertEqual([len(v) for v in self.games.values()], [2, 2, 2, 3])
        for builds in self.games.values():
            for game in builds:
                for q in game["quality"].values():
                    self.assertEqual(len(q["checks"]), 40)
                    self.assertEqual(len(q["runs"]), 8)
                    self.assertTrue(all(r["allValid"] and not r["errors"] for r in q["runs"]))

    def test_mismatched_evidence_rejected(self):
        for key in ("seed", "layout", "policy"):
            bad = copy.deepcopy(self.data)
            bad[2]["runs"][0]["quality"]["final"]["runs"][0][key] = "mismatched"
            with self.assertRaises(AssertionError):
                study.design(bad)
        bad = copy.deepcopy(self.data)
        bad[2]["runs"][1]["files"]["fx.js"]["bytes"] = -1
        with self.assertRaises(AssertionError):
            study.design(bad)

    def test_preimplementation_agreement_and_ownership(self):
        for game in self.games["revised"]:
            lead, sol = game["phases"][0]["participants"]
            handoff = next(e for e in lead["events"] if e["cmd"] == "brief" and e["accepted"])
            agreed = next(e for e in sol["events"] if e["cmd"] == "agree" and e["accepted"])
            self.assertGreater(handoff["testTokens"], 0)
            self.assertLessEqual(handoff["end"], sol["events"][0]["offset"])
            self.assertLessEqual(sol["events"][0]["offset"], agreed["offset"])
            for r in (lead, sol):
                for e in r["events"]:
                    if e.get("saved"):
                        self.assertGreaterEqual(e["end"], agreed["end"])
            by_role = {"lead": [], "sol": []}
            for phase in game["phases"]:
                for participant in phase["participants"]:
                    role = participant["role"]
                    by_role[role].extend(participant["events"])
                    for e in participant["events"]:
                        if e.get("saved"):
                            self.assertEqual(e["args"][0] == "core.js", role == "sol")
            final_save = max(e["end"] for e in by_role["sol"] if e.get("saved"))
            counts = set()
            for events in by_role.values():
                last = [e for e in events if e["cmd"] == "verify"][-1]
                self.assertGreaterEqual(last["offset"], final_save)
                self.assertTrue(last["passed"])
                self.assertGreater(last["assertions"], 0)
                counts.add(last["assertions"])
            self.assertEqual(len(counts), 1)
            self.assertEqual(game["handoff"]["final_sha256"], game["files"]["core.js"]["sha256"])

    def test_source_read_protocol(self):
        for i, game in enumerate(self.games["revised"]):
            row = self.full["builds"]["revised"][i]
            self.assertEqual(row["core_edits"], 0)
            self.assertGreater(row["checkpoints"], 0)
            self.assertGreater(row["meter_input"], 0)
            all_events = [e for phase in game["phases"] for e in phase["participants"][0]["events"]]
            inspects = [e for e in all_events if e["cmd"] == "inspect"]
            self.assertTrue(all(e["reason"] for e in inspects))
            self.assertFalse([e for e in all_events if e["cmd"] == "read" and e["args"][0] == "core.js"])
            self.assertEqual(row["core_reads"], sum(e["sourceIn"] for e in inspects))
            self.assertLessEqual(row["core_reads"], row["reads"])
            self.assertAlmostEqual(row["lead_input"] + row["lead_output"], row["leader"])
        earlier = self.full["cohorts"]["planned"]["arms"]["duo"]
        self.assertEqual(earlier["core_reads"], 10645)
        self.assertEqual(earlier["before_check"], 2872.5)

    def test_worker_round_trips_are_inside_the_timer(self):
        for i, game in enumerate(self.games["revised"]):
            row = self.full["builds"]["revised"][i]
            count = 0
            for phase in game["phases"]:
                lead = phase["participants"][0]
                self.assertEqual(lead["events"][0]["offset"], 0)
                self.assertEqual(lead["events"][-1]["end"], phase["seconds"])
                for p in phase["participants"]:
                    for e in p["events"]:
                        self.assertTrue(0 <= e["offset"] <= e["end"] <= phase["seconds"])
                    if p["role"] == "sol":
                        count += sum(e["cmd"] == "repair" for e in p["events"])
            self.assertEqual(count, row["requests"])
            self.assertEqual(row["seconds"], sum(p["seconds"] for p in game["phases"]))
            self.assertLessEqual(row["fix_dispatch"], row["repair_elapsed"])
            self.assertLessEqual(row["repair_elapsed"], row["seconds"])
            self.assertLessEqual(row["worker_fix_cost"], row["roles"]["sol"]["cost"])

    def test_overlap_clips_to_window_without_double_counting(self):
        events = [dict(cmd="await", offset=i, end=j) for i, j in [(5,11), (3,6), (18,31), (20,23)]]
        events.append(dict(cmd="check", offset=12, end=17))
        self.assertEqual(study.overlap(events, 4, 21), 10)
        self.assertEqual(study.overlap(events, 11, 18), 0)
        self.assertEqual(study.overlap(events, 7, 9), 2)
        for row in self.full["builds"]["revised"]:
            self.assertLessEqual(row["repair_await"], row["repair_elapsed"])
            self.assertLessEqual(row["test_output"], row["brief_out"])

    def test_selecting_repeats_never_changes_controls(self):
        self.assertEqual(study.COHORTS, {"planned":(0, 1), "fixed":(1, 2), "all":(0, 1, 2)})
        for report in self.reports.values():
            groups = report["cohorts"]
            for label, indices in study.COHORTS.items():
                result = groups[label]
                for name in study.old.ROSTERS:
                    self.assertEqual(groups["planned"]["arms"][name], result["arms"][name])
                rows = [report["builds"]["revised"][i] for i in indices]
                merged = result["arms"]["revised"]
                self.assertEqual(merged["builds"], len(rows))
                for k in study.METRICS:
                    self.assertAlmostEqual(mean(x[k] for x in rows), merged[k])
                for k in (*study.old.COUNTS, "restarts", "boss_reached", "other_checks"):
                    self.assertEqual(sum(x[k] for x in rows), merged[k])
                for ctrl, deltas in result["change_percent"].items():
                    for k in study.METRICS:
                        base = result["arms"][ctrl][k]
                        if base:
                            self.assertAlmostEqual(100 * (merged[k]-base) / base, deltas[k])
                        else:
                            self.assertIsNone(deltas[k])
                self.assertEqual(result["leader_target"], 30231)
                self.assertEqual(result["leader_target_met"], merged["leader"] <= 30231)

    def test_primary_claims_and_draft_timing(self):
        planned = self.full["cohorts"]["planned"]
        arms = planned["arms"]
        old, new = arms["duo"], arms["revised"]
        self.assertEqual(old["lead_input"] - new["lead_input"], 12423)
        self.assertEqual(new["lead_output"] - old["lead_output"], 11721.5)
        self.assertEqual(new["leader"], 37838.5)
        self.assertEqual(new["core_reads"], 0)
        self.assertAlmostEqual(new["cost"], 156.4907)
        self.assertAlmostEqual(new["seconds"], 794.7185)
        self.assertAlmostEqual(new["seconds"] - old["seconds"], 127.732)
        self.assertAlmostEqual(new["draft"] - old["draft"], 109.9825)
        self.assertEqual((new["checks"], new["scripted_wins"]), (79, 12))
        for cohort in self.full["cohorts"].values():
            self.assertFalse(cohort["leader_target_met"])
            self.assertFalse(cohort["faster_than_solo"])
            self.assertGreater(cohort["change_percent"]["duo"]["cost"], 0)
        for builds in self.full["builds"].values():
            for row in builds:
                self.assertAlmostEqual(row["draft"] + row["after_draft"], row["seconds"])

    def test_rates_and_break_even(self):
        for label, pooled in self.full["cohorts"].items():
            worker = pooled["arms"]["revised"]["roles"]["sol"]
            budget = pooled["arms"]["solo"]["cost"] - pooled["arms"]["revised"]["roles"]["lead"]["cost"]
            self.assertAlmostEqual(budget, pooled["sol_budget"])
            factor = pooled["sol_rate_fraction"]
            self.assertAlmostEqual(study.score.price(worker, study.RATES["lead"])*factor, budget)
            if factor >= 0:
                rates = {**study.RATES, "sol":(factor, 4*factor)}
                other = study.report(rates, data=self.data)["cohorts"][label]["arms"]
                self.assertAlmostEqual(other["solo"]["cost"], other["revised"]["cost"])
        free = study.report({r:(0, 0) for r in study.RATES}, data=self.data)["cohorts"]["all"]
        self.assertIsNone(free["sol_rate_fraction"])
        for ctrl in study.old.ROSTERS:
            self.assertIsNone(free["change_percent"][ctrl]["cost"])
        parity = study.report({r:(1, 4) for r in study.RATES}, data=self.data)["builds"]
        for name, builds in parity.items():
            for i, row in enumerate(builds):
                self.assertAlmostEqual(row["cost"], self.full["builds"][name][i]["parity"])

    def test_repricing_only_changes_replacement_output(self):
        for key, games in self.games.items():
            for i, game in enumerate(games):
                row = self.full["builds"][key][i]
                other = self.adjusted["builds"][key][i]
                for k in ["seconds", "input", "core_reads", "lead_input", *study.old.COUNTS]:
                    self.assertEqual(row[k], other[k])
                for role, r in row["roles"].items():
                    events = [e for p in game["phases"] for a in p["participants"]
                              if a["role"] == role for e in a["events"]]
                    self.assertEqual(sum(e["in"] for e in events), r["input"])
                    difference = sum(e["out"] - e["rewrite"]["outDelta"] for e in events if "rewrite" in e)
                    self.assertEqual(r["output"] - difference, other["roles"][role]["output"])
        self.assertEqual(self.adjusted["cohorts"]["all"]["arms"]["team"]["leader"], 41651.5)

    def test_csv_covers_all_builds_stages_and_accounting_methods(self):
        keys = set()
        for row in read_rows("results.csv"):
            key = (row["setup"], int(row["build"]), row["checkpoint"], row["rewrites"])
            self.assertNotIn(key, keys)
            keys.add(key)
            setup, build, stage, method = key
            self.assertIn(method, ("whole", "changes"))
            got = self.reports[stage, method == "changes"]["builds"][setup][build-1]
            for a, b in (("cost_units","cost"), ("leader_tokens","leader"), ("total_tokens","total"),
                         ("seconds","seconds"), ("checks","checks"), ("core_reads","core_reads"),
                         ("scripted_wins","scripted_wins"), ("stationary_losses","stationary_losses")):
                self.assertAlmostEqual(float(row[a]), got[b], 5)
            for role in study.RATES:
                for n in ("input", "output"):
                    self.assertEqual(int(row[role+"_"+n]), got["roles"].get(role, {}).get(n, 0))
        self.assertEqual(len(keys), 36)

    def test_proxy_and_complete_run_powers_stay_separate(self):
        powers = read_rows("powers.csv")
        keys = set()
        for rec in powers:
            name, i, stage = rec["setup"], int(rec["build"])-1, rec["checkpoint"]
            keys.add((name, i, stage))
            q = self.games[name][i]["quality"][stage]
            self.assertEqual(int(rec["first_offers"]) >= 6, q["checks"][study.CHECK])
            self.assertGreaterEqual(int(rec["full_run_offers"]), int(rec["selected"]))
            self.assertGreaterEqual(int(rec["full_run_offers"]), 6)
        self.assertEqual(len(keys), 18)
        duo = self.full["cohorts"]["planned"]["arms"]["duo"]
        self.assertEqual(duo["checks"], 78)
        self.assertEqual(duo["other_checks"], 78)
        self.assertEqual(duo["scripted_wins"], 11)

    def test_perturbations_have_real_specific_effects(self):
        variants = {"damage", "cooldown", "offer", "boss", "mute"}
        changes = read_json("mutations.json")
        for game in self.games["revised"]:
            sample = changes[game["slot"]]
            self.assertEqual(set(sample["variants"]), variants)
            self.assertEqual(set(sample["checks"]), variants | {"intact"})
            for k, probe in sample["checks"].items():
                self.assertEqual(set(probe["external"]), variants)
                self.assertEqual([f for f, ok in probe["external"].items() if not ok],
                                 [] if k == "intact" else [k])
                if k in ("intact", "mute"):
                    self.assertTrue(probe["shared_passed"])
                self.assertGreater(probe["assertions"], 0)

    def test_repair_exercise_is_matched_and_separate(self):
        raw = read_json("repairs.json")
        standard = repairs.report()
        self.assertEqual(set(raw), set(standard["builds"]))
        for game in self.games["revised"]:
            key = game["slot"]
            inj = raw[key]["injection"]
            self.assertEqual(inj["pristine"], game["files"]["core.js"]["sha256"])
            self.assertNotEqual(inj["pristine"], inj["start"])
            self.assertTrue(inj["intact"]["passed"] and inj["broken"]["dash"])
            self.assertFalse(inj["broken"]["passed"])
            self.assertLess(inj["broken"]["trace"]["second"], inj["broken"]["trace"]["first"])
            for who, path in raw[key]["paths"].items():
                result = standard["builds"][key][who]
                self.assertNotEqual(inj["start"], path["final_sha256"])
                same = inj["pristine"] == path["final_sha256"]
                self.assertEqual(same, result["restored"])
                self.assertEqual(same, not path["diff"])
                self.assertEqual(result["protection"], path["verification"][0]["trace"]["protection"])
                self.assertTrue(all(x["passed"] for x in path["verification"]))
                self.assertEqual(path["failures"], self.full["builds"]["revised"]
                                 [list(raw).index(key)]["failures"])
                self.assertEqual(result["leader"], sum(path["lead"].values()))
                self.assertEqual(result["worker"], sum(path["sol"].values()))
                self.assertEqual(result["checks"], 40-len(path["failures"]))
                self.assertAlmostEqual(result["cost"], sum(study.score.price(path[r], study.RATES[r])
                                                           for r in ("lead", "sol")))
                self.assertGreater(result["edits"], 0)
                self.assertIn("test", [e["cmd"] for e in path["events"]])
                self.assertEqual(bool(path["accept"]), who == "sol")
                if who == "sol":
                    self.assertGreater(path["accept"]["seconds"], 0)
                    self.assertAlmostEqual(result["work"]+path["accept"]["seconds"], result["seconds"])
                else:
                    self.assertEqual(result["work"], result["seconds"])
                    self.assertEqual(result["worker"], 0)
        for role, summary in standard["mean"].items():
            self.assertEqual(summary["possible"], 120)
            self.assertEqual(summary["checks"], 119)
            self.assertEqual(summary["restored"], 1 if role == "lead" else 3)
            for k in ("seconds", "leader", "total", "cost"):
                self.assertEqual(summary[k], mean(r[role][k] for r in standard["builds"].values()))

    def test_balance_replay_compares_identical_seed_sets(self):
        work = read_json("balance.json")
        for version in ("initial", "final"):
            self.assertEqual([r["seed"] for r in work[version]], [31,1,2,3,4])
            self.assertEqual(work[version][0]["mode"], "won")
            self.assertTrue(all(r["mode"] == "lost" and "2" in r["waves"] for r in work[version][1:]))
        self.assertEqual([work[k][0]["hp"] for k in ("initial", "final")], [5,1])

    def test_responsive_menu_evidence(self):
        layout = read_json("layout.json")
        for game in self.games["revised"]:
            sample = layout[game["slot"]]
            self.assertEqual(set(sample), {"360", "390", "844", "1280"})
            for w, checks in sample.items():
                self.assertEqual(checks["width"], int(w))
                self.assertEqual(len(set(checks["choices"])), 3)
                self.assertFalse(checks["errors"])

    def test_frame_samples_have_balanced_order(self):
        d = read_json("pacing.json")
        self.assertEqual((d["warmupMs"], d["windowMs"]), (600, 2400))
        self.assertEqual(len(d["samples"]), 162)
        names = sorted(f"{key}/{i+1}" for key, runs in self.games.items() for i in range(len(runs)))
        for screen in ("phone", "desktop"):
            orders = []
            for i in range(1,10):
                rows = [r for r in d["samples"] if r["round"] == i and r["screen"] == screen]
                self.assertEqual(sorted(r["entry"] for r in rows), names)
                orders.append([r["entry"] for r in rows])
                for row in rows:
                    a = sorted(row["intervals"])
                    for key, q in [("median", .5), ("p95", .95)]:
                        self.assertEqual(a[math.ceil(len(a)*q)-1], row[key])
                    self.assertEqual(sum(t > 25 for t in a), row["over25"])
            for column in zip(*orders):
                self.assertEqual(sorted(column), names)

    def test_replayed_patches_are_bounded_and_use_original_event_costs(self):
        patcher = module("patches")
        copy_before = copy.deepcopy(self.data)
        counter = patcher.report(data=self.data)
        self.assertEqual(copy_before, self.data)
        edits = read_json("replacements.json")
        for name, rows in counter["builds"].items():
            for i, row in enumerate(rows):
                raw = self.full["builds"][name][i]
                source = [r for r in edits if r["setup"] == name and r["build"] == i+1]
                for k in ("seconds", "input", "core_reads", *study.old.COUNTS):
                    self.assertEqual(row[k], raw[k])
                for role, part in row["roles"].items():
                    saved = sum(max(0, r["original"]-r["patch"]) for r in source if r["role"] == role)
                    self.assertEqual(raw["roles"][role]["output"]-part["output"], saved)
                    self.assertLessEqual(part["cost"], raw["roles"][role]["cost"])
        cash = counter["cohorts"]["planned"]["arms"]["revised"]
        self.assertEqual(cash["leader"], 27102)
        self.assertAlmostEqual(cash["cost"], 113.5447)
        broken = copy.deepcopy(edits)
        broken[0]["used"] += 1
        with self.assertRaises(AssertionError):
            patcher.report(data=self.data, records=broken)

    def test_original_immunity_score_is_not_replaced_by_follow_up(self):
        evidence = read_json("immunity.json")
        self.assertEqual(len(evidence), 9)
        for name, games in self.games.items():
            for i, game in enumerate(games, 1):
                trace = evidence[f"{name}/{i}"]
                raw = trace["raw"]
                scored = game["quality"]["final"]["checks"]["Ordinary damage and temporary immunity"]
                self.assertEqual(scored, raw["passed"])
                self.assertEqual([x["seed"] for x in trace["cases"]], [7241, 7711])
                for x in trace["cases"]:
                    self.assertEqual(x["before"]["invuln"], 0)
                    self.assertEqual(x["before"]["hp"]-1, x["first"]["hp"])
                    self.assertEqual(x["first"]["hp"], x["second"]["hp"])
                    self.assertEqual(x["second"]["hp"], x["third"]["hp"])
                    self.assertEqual(x["ready"]["invuln"], 0)
                    self.assertEqual(x["later"]["hp"], x["ready"]["hp"]-1)
                    self.assertTrue(x["passed"])
        miss = evidence["revised/2"]
        self.assertFalse(miss["raw"]["passed"])
        self.assertGreater(miss["raw"]["before"]["invuln"], .9)
        self.assertLess(miss["raw"]["before"]["hp"], miss["startHp"])

    def test_second_opening_replay(self):
        runs = read_json("opening.json")
        for version in ["initial","final"]:
            trial = runs[version]
            self.assertEqual(len(trial["opening"]), 24)
            self.assertEqual(trial["opening"].count(0), trial["empty"])
            self.assertEqual(max(trial["opening"]), trial["peak"])
            self.assertEqual(trial["trace"][-1][3], "lost")
        self.assertEqual(runs["initial"]["empty"], 6)
        self.assertEqual(runs["final"]["empty"], 0)

    def test_third_opening_and_operator_exclusion(self):
        runs = read_json("pressure.json")
        for version in ("initial", "final"):
            self.assertEqual([r["seed"] for r in runs[version]], [47,48,49,50])
            for run in runs[version]:
                samples = [s[2] for s in run["trace"]]
                self.assertAlmostEqual(run["mean"], mean(samples))
                self.assertEqual(run["peak"], max(samples))
                self.assertEqual(run["empty"], samples.count(0))
        record = self.games["revised"][2]["operator_notes"]
        self.assertFalse(record["delivered_to_lead"] or record["in_harness"])
        self.assertEqual(sum(record["sol_output_tokens"]), 708)


if __name__ == "__main__":
    unittest.main()
