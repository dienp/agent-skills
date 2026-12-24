"""Check comparison invariants, including agreement with the earlier Mothlight study."""
import copy
import csv
import hashlib
import json
import math
import unittest

import compare as study


class ComparisonTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = study.read_data()
        cls.groups = study.design(*cls.raw)
        cls.whole = study.report(data=cls.raw)
        cls.changes = study.report(changes=True, data=cls.raw)

    def test_frozen_controls_and_task(self):
        fingerprint = hashlib.sha256(study.score.DATA.read_bytes()).hexdigest()
        self.assertEqual(fingerprint, "99ff75810c1a84368ca815587b6c273122c5306f8fa62e786a699efe8d0ea052")
        self.assertEqual(self.raw[1]["common_files"]["task.md"], self.raw[0]["task_sha256"])
        for group in self.groups.values():
            for arm in group.values():
                self.assertEqual(arm["quality"]["first"]["checks"].keys(),
                                 arm["quality"]["final"]["checks"].keys())
                for q in arm["quality"].values():
                    self.assertEqual(len(q["checks"]), 40)
                    self.assertEqual(len(q["runs"]), 8)

    def test_baseline_score_parity(self):
        for changed in (False, True):
            for stage in ("first", "final"):
                controls = study.score.report(self.raw[0], study.RATES, stage, changed)
                actual = study.report(checkpoint=stage, changes=changed, data=self.raw)
                for group in study.SLOTS + ["mean"]:
                    expected = controls["mean"] if group == "mean" else controls["pairs"][group]
                    observed = actual["mean"] if group == "mean" else actual["trials"][group]
                    for k in ("solo", "team"):
                        for metric in study.METRICS + ("checks", "scripted_wins"):
                            self.assertAlmostEqual(expected[k][metric], observed["arms"][k][metric])

    def test_timing_and_dispatch(self):
        first = study.report(checkpoint="first", data=self.raw)
        for slot, group in self.groups.items():
            for name, arm in group.items():
                phase = arm["phases"][0]
                lead = phase["participants"][0]
                self.assertEqual(lead["events"][0]["offset"], 0)
                self.assertEqual(phase["seconds"], lead["events"][-1]["end"])
                self.assertEqual(first["trials"][slot]["arms"][name]["seconds"], phase["seconds"])
                delivered = self.whole["trials"][slot]["arms"][name]
                self.assertEqual(delivered["seconds"], sum(x["seconds"] for x in arm["phases"]))
                self.assertAlmostEqual(delivered["draft"] + delivered["after_draft"], delivered["seconds"])
                for r in phase["participants"][1:]:
                    brief = next(e["end"] for e in lead["events"] if e["cmd"] == "brief")
                    self.assertGreaterEqual(r["events"][0]["offset"], brief)
                    self.assertLessEqual(r["events"][-1]["end"], phase["seconds"])

    def test_counts_at_message_boundaries(self):
        for slot, group in self.groups.items():
            for name, arm in group.items():
                for changed, dataset in [(False, self.whole), (True, self.changes)]:
                    obs = dataset["trials"][slot]["arms"][name]
                    for role in study.ROSTERS[name]:
                        events = [e for p in arm["phases"] for r in p["participants"]
                                  if r["role"] == role for e in r["events"]]
                        outputs = sum(e["rewrite"]["outDelta"] if changed and "rewrite" in e else e["out"]
                                      for e in events)
                        self.assertEqual(obs["roles"][role]["input"], sum(e["in"] for e in events))
                        self.assertEqual(obs["roles"][role]["output"], outputs)
                    self.assertEqual(obs["leader"], obs["roles"]["lead"]["total"])
                    self.assertEqual(obs["total"], sum(r["total"] for r in obs["roles"].values()))
                    self.assertLessEqual(obs["core_reads"] + obs["ui_reads"], obs["reads"])

    def test_equal_prices_and_zero_rates(self):
        equal = study.report(rates={k: (1, 4) for k in study.RATES}, data=self.raw)
        free = study.report(rates={k: (0, 0) for k in study.RATES}, data=self.raw)
        for row in equal["mean"]["arms"].values():
            self.assertAlmostEqual(row["cost"], row["parity"])
        self.assertIsNone(free["mean"]["sol_fraction_at_break_even"])
        self.assertIsNone(free["mean"]["duo_change_percent"]["solo"]["cost"])
        self.assertEqual(free["mean"]["arms"]["duo"]["cost"], 0)

    def test_price_threshold_and_luna_isolation(self):
        for sample in (self.whole, self.changes):
            for result in [*sample["trials"].values(), sample["mean"]]:
                rows = result["arms"]
                self.assertNotIn("luna", rows["duo"]["roles"])
                rate = result["sol_fraction_at_break_even"]
                if rate < 0:
                    self.assertGreater(rows["duo"]["roles"]["lead"]["cost"], rows["solo"]["cost"])
                else:
                    worker = rows["duo"]["roles"]["sol"]
                    self.assertAlmostEqual((worker["input"] + 4*worker["output"]) * rate / 1000
                                           + rows["duo"]["roles"]["lead"]["cost"], rows["solo"]["cost"])
        revised = study.report(rates={**study.RATES, "luna": (25, 100)}, data=self.raw)
        self.assertEqual(self.whole["mean"]["arms"]["duo"], revised["mean"]["arms"]["duo"])
        self.assertGreater(revised["mean"]["arms"]["team"]["cost"], self.whole["mean"]["arms"]["team"]["cost"])

    def test_mismatched_controls_rejected(self):
        broken = copy.deepcopy(self.raw)
        broken[1]["runs"][0]["quality"]["first"]["runs"][0]["seed"] = 7
        with self.assertRaises(AssertionError):
            study.report(data=broken)

    def test_csv_matches_each_cost_and_checkpoint(self):
        with (study.HERE / "results.csv").open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 24)
        observed = set()
        cache = {}
        for row in rows:
            stage, mode = row["checkpoint"], row["rewrites"]
            key = (stage, mode, row["setup"], row["build"])
            self.assertNotIn(key, observed)
            observed.add(key)
            if (stage, mode) not in cache:
                cache[stage, mode] = study.report(checkpoint=stage, changes=mode == "changes", data=self.raw)
            slot = study.SLOTS[int(row["build"])-1]
            expected = cache[stage, mode]["trials"][slot]["arms"][row["setup"]]
            for column, metric in [("seconds", "seconds"), ("leader_tokens", "leader"),
                                   ("total_tokens", "total"), ("cost_units", "cost"), ("parity", "parity")]:
                self.assertAlmostEqual(float(row[column]), expected[metric], places=5)
            for metric in study.COUNTS + ("reads", "repeat_status", "core_reads", "ui_reads"):
                self.assertEqual(int(row[metric]), expected[metric])

    def test_changes_and_average_deltas(self):
        for name in study.ROSTERS:
            a, b = [r["mean"]["arms"][name] for r in (self.whole, self.changes)]
            for key in ("seconds", "input", "draft", "reads", "status_input") + study.COUNTS:
                self.assertEqual(a[key], b[key])
            self.assertGreaterEqual(a["output"], b["output"])
            self.assertEqual(a["possible"], 80)
            self.assertEqual(a["scripted_runs"], 12)
            self.assertEqual(a["stationary_runs"], 4)
        for base in ("solo", "team"):
            for metric in study.METRICS:
                sums = {k: sum(r["arms"][k][metric] for r in self.whole["trials"].values())
                        for k in [base, "duo"]}
                want = 100*(sums["duo"]/sums[base]-1)
                self.assertAlmostEqual(self.whole["mean"]["duo_change_percent"][base][metric], want)

    def test_handoff_and_layout(self):
        with (study.HERE / "integration.csv").open(newline="") as f:
            entries = list(csv.DictReader(f))
        self.assertEqual([row["pair"] for row in entries], study.SLOTS)
        layout = json.loads((study.HERE / "layout.json").read_bytes())
        for row in entries:
            arm = self.groups[row["pair"]]["duo"]
            self.assertEqual(row["final_sha256"], arm["files"]["core.js"]["sha256"])
            self.assertLessEqual(int(row["matched_lines"]), min(int(row["handoff_lines"]), int(row["final_lines"])))
            self.assertEqual(set(layout[row["pair"]]), {"360", "390", "844", "1280"})
            for image in layout[row["pair"]].values():
                self.assertFalse(image["errors"])
                self.assertEqual(len(image["choices"]), 3)
                self.assertTrue(image["calls"])
                self.assertFalse(image["outside"])
                self.assertFalse(image["overlaps"])
        controls = json.loads((study.HERE.parent / "layout.json").read_bytes())
        for slot in study.SLOTS:
            for name in ("solo/final", "team/final"):
                games = controls[slot][name]
                self.assertEqual(set(games), set(layout[slot]))
                for record in games.values():
                    self.assertFalse(record["outside"] or record["overlaps"] or record["errors"])

    def test_quality_and_power_audit_remain_separate(self):
        with (study.HERE / "powers.csv").open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 12)
        cases = {(r["pair"], r["arm"], r["checkpoint"]) for r in rows}
        self.assertEqual(cases, {(s, a, phase) for s in study.SLOTS for a in study.ROSTERS
                                 for phase in ("first", "final")})
        proxy = "At least six named powers across seeds"
        for row in rows:
            game = self.groups[row["pair"]][row["arm"]]
            evidence = game["quality"][row["checkpoint"]]
            self.assertEqual(evidence["checks"][proxy], int(row["first_offer_pool"]) >= 6)
            self.assertGreaterEqual(int(row["picked"]), 6)
            self.assertLessEqual(int(row["picked"]), int(row["full_run_pool"]))
            self.assertTrue(all(run["retry"] and run["allValid"] and not run["errors"]
                                for run in evidence["runs"]))
            misses = [name for name, ok in evidence["checks"].items() if not ok]
            if row["arm"] == "duo":
                self.assertEqual(misses, [proxy])
                self.assertEqual(int(row["picked"]), 8)
            else:
                self.assertFalse(misses)
        self.assertEqual(self.whole["mean"]["arms"]["duo"]["checks"], 78)

    def test_token_and_cost_bridge(self):
        for scenario in (self.whole, self.changes):
            result = scenario["mean"]
            solo = result["arms"]["solo"]
            duo = result["arms"]["duo"]
            a, b = solo["roles"]["lead"], duo["roles"]["lead"]
            added_input = b["input"] - a["input"]
            saved_output = a["output"] - b["output"]
            self.assertEqual((added_input, saved_output), (8420, 3470))
            self.assertEqual(added_input - saved_output, duo["leader"] - solo["leader"])
            self.assertEqual(duo["reads"] - solo["reads"], 8168)
            input_rate, output_rate = study.RATES["lead"]
            saved_cost = (saved_output * output_rate - added_input * input_rate) / 1000
            self.assertAlmostEqual(result["sol_budget"], saved_cost)
            self.assertAlmostEqual(duo["roles"]["sol"]["cost"] - saved_cost,
                                   duo["cost"] - solo["cost"])
            self.assertTrue(scenario["trials"]["reverse"]["sol_budget"] < 0)
            self.assertLess(scenario["trials"]["primary"]["sol_fraction_at_break_even"], .4)

    def test_initial_submissions_are_the_frozen_deliveries(self):
        for group in self.groups.values():
            for game in group.values():
                self.assertEqual(game["first_files"], game["files"])
                self.assertEqual(game["quality"]["first"], game["quality"]["final"])
                self.assertEqual([p["name"] for p in game["phases"]], ["build"])
        for roster in ("solo", "duo"):
            self.assertEqual(self.whole["mean"]["arms"][roster], self.changes["mean"]["arms"][roster])
        self.assertGreater(self.whole["mean"]["arms"]["team"]["leader"],
                           self.changes["mean"]["arms"]["team"]["leader"])

    def test_balance_of_pacing_windows(self):
        pacing = json.loads((study.HERE / "pacing.json").read_bytes())
        games = {f"{trial}/{name}" for trial in study.SLOTS for name in study.ROSTERS}
        self.assertEqual(len(pacing["samples"]), 72)
        for size in ["desktop", "phone"]:
            rows = [s for s in pacing["samples"] if s["screen"] == size]
            for i in range(6):
                self.assertEqual({s["entry"] for s in rows[i::6]}, games)
                self.assertEqual({s["entry"] for s in rows if s["round"] == i+1}, games)
            for row in rows:
                values = sorted(row["intervals"])
                self.assertGreaterEqual(sum(values), pacing["windowMs"]-1)
                self.assertEqual(values[math.ceil(.95 * len(values)) - 1], row["p95"])
                self.assertEqual(sum(t > 25 for t in values), row["over25"])


if __name__ == "__main__":
    unittest.main()
