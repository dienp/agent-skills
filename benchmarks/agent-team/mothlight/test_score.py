"""Consistency and sensitivity checks for the offline Mothlight results."""
import copy
import csv
import hashlib
import json
import math
import unittest

import score


class TestScore(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(score.DATA.read_text(encoding="utf-8"))
        self.rates = dict(lead=(1, 4), sol=(.4, 1.6), luna=(.15, .6))

    def run_study(self, checkpoint="final"):
        return score.report(self.data, self.rates, checkpoint)

    def test_matched_inputs_and_controls(self):
        reference = self.data["pairs"][0]["arms"][0]
        task = score.DATA.with_name("task.md").read_bytes()
        self.assertEqual(self.data["task_sha256"], hashlib.sha256(task).hexdigest())
        for pair in self.data["pairs"]:
            for arm in pair["arms"]:
                for filename in ("index.html", "fx.js"):
                    self.assertEqual(reference["files"][filename], arm["files"][filename])
                    self.assertEqual(arm["files"][filename], arm["first_files"][filename])
                for q in arm["quality"].values():
                    self.assertEqual(set(reference["quality"]["first"]["checks"]), set(q["checks"]))
                    self.assertEqual(len(q["checks"]), 40)
                    self.assertEqual(len([r for r in q["runs"] if r["policy"] == "steer"]), 6)
                    self.assertEqual({(r["layout"], r["seed"], r["policy"]) for r in q["runs"]},
                                     {(layout, seed, "steer" if seed else "stationary")
                                      for layout in ("phone", "desktop") for seed in (0, 41, 307, 991)})

    def test_csv_matches_recorded_runs(self):
        with score.DATA.with_name("results.csv").open(encoding="utf-8", newline="") as src:
            records = list(csv.DictReader(src))
        keys = {(r["pair"], r["arm"], r["stage"], r["rewrite_mode"]) for r in records}
        self.assertEqual(len(keys), 16)
        self.assertEqual(len(records), len(keys))
        for r in records:
            out = score.report(self.data, self.rates, r["stage"], r["rewrite_mode"] == "changes")
            result = out["pairs"][r["pair"]][r["arm"]]
            self.assertEqual(float(r["illustrative_cost"]), round(result["cost"], 3))
            self.assertEqual(float(r["parity_cost"]), round(result["parity"], 3))
            self.assertEqual(float(r["seconds"]), round(result["seconds"], 3))
            self.assertEqual(int(r["leader_tokens"]), result["leader"])
            self.assertEqual(int(r["total_tokens"]), result["total"])
            for k in ("checks", "possible", "scripted_wins", "scripted_runs"):
                self.assertEqual(int(r[k]), result[k])

    def test_handoff_sources_and_diagnostics(self):
        with score.DATA.with_name("integration.csv").open(encoding="utf-8", newline="") as src:
            records = list(csv.DictReader(src))
        layout = json.loads(score.DATA.with_name("layout.json").read_text(encoding="utf-8"))
        self.assertEqual(len(records), 4)
        for pair in self.data["pairs"]:
            team = next(a for a in pair["arms"] if a["arm"] == "team")
            match = [r for r in records if r["pair"] == pair["id"]]
            self.assertEqual({r["file"] for r in match}, {"ui.js", "core.js"})
            for r in match:
                self.assertEqual(r["final_sha256"], team["files"][r["file"]]["sha256"])
                self.assertLessEqual(int(r["matched_lines"]), min(int(r["handoff_lines"]), int(r["final_lines"])))
            for phase in ("team/handoff", "team/final", "solo/final"):
                shots = layout[pair["id"]][phase]
                self.assertEqual(set(shots), {"360", "390", "844", "1280"})
                for snap in shots.values():
                    self.assertEqual(snap["mode"], "choice")
                    self.assertFalse(snap["errors"])
                    self.assertEqual(len(snap["choices"]), 3)

    def test_order_and_time(self):
        first, final = self.run_study("first"), self.run_study()
        for name, pair in final["pairs"].items():
            for arm in ("solo", "team"):
                a, b = first["pairs"][name][arm], pair[arm]
                self.assertGreaterEqual(b["seconds"], a["seconds"])
                self.assertGreaterEqual(b["leader"], a["leader"])
                self.assertGreaterEqual(b["cost"], a["cost"])
                self.assertAlmostEqual(b["seconds"], sum(b["phases"].values()))
        self.assertEqual(final["mean"]["team"]["possible"], 80)

    def test_frame_samples_rotate_every_entry(self):
        pacing = json.loads(score.DATA.with_name("pacing.json").read_text(encoding="utf-8"))
        entries = {f'{p["id"]}/{a["arm"]}' for p in self.data["pairs"] for a in p["arms"]}
        self.assertEqual(len(pacing["samples"]), 32)
        for name in ("desktop", "phone"):
            rows = [s for s in pacing["samples"] if s["screen"] == name]
            for position in range(4):
                self.assertEqual({s["entry"] for s in rows[position::4]}, entries)
            for s in rows:
                values = sorted(s["intervals"])
                self.assertGreaterEqual(sum(values), pacing["windowMs"] - 1)
                self.assertEqual(values[math.ceil(.95*len(values))-1], s["p95"])
                self.assertEqual(sum(t > 25 for t in values), s["over25"])

    def test_rate_units_and_role_isolation(self):
        self.assertEqual(score.price({"input": 5000, "output": 12000}, (1, .4)), 9.8)
        before = self.run_study()
        self.rates["sol"] = self.rates["luna"] = (0, 0)
        after = self.run_study()
        self.assertEqual(before["mean"]["solo"], after["mean"]["solo"])
        for pair in after["pairs"].values():
            self.assertAlmostEqual(pair["team"]["cost"], pair["team"]["roles"]["lead"]["cost"])

    def test_parity_and_break_even(self):
        self.rates = {k: (1, 4) for k in score.MODELS}
        result = self.run_study()
        for name, v in [*result["pairs"].items(), ("mean", result["mean"])]:
            self.assertAlmostEqual(v["team"]["parity"], v["team"]["cost"])
            x = v["common_worker_fraction_at_break_even"]
            if x < 0:
                self.assertGreater(v["team"]["roles"]["lead"]["cost"], v["solo"]["cost"])
            else:
                rates = dict(lead=(1, 4), sol=(x, 4*x), luna=(x, 4*x))
                revised = score.report(self.data, rates, "final")
                pair = revised["mean"] if name == "mean" else revised["pairs"][name]
                self.assertAlmostEqual(pair["team"]["cost"], pair["solo"]["cost"])

    def test_changed_lines_keep_inputs_and_timing(self):
        base = self.run_study()
        changes = score.report(self.data, self.rates, "final", True)
        for name, pair in base["pairs"].items():
            for arm in ("team", "solo"):
                row = changes["pairs"][name][arm]
                self.assertEqual(row["input"], pair[arm]["input"])
                self.assertEqual(row["seconds"], pair[arm]["seconds"])
                self.assertEqual(row["checks"], pair[arm]["checks"])
                self.assertGreater(row["output"], 0)

    def test_changed_line_break_even(self):
        estimate = score.report(self.data, self.rates, "final", True)
        for key in ("primary", "reverse", "mean"):
            sample = estimate["mean"] if key == "mean" else estimate["pairs"][key]
            f = sample["common_worker_fraction_at_break_even"]
            if f < 0:
                self.assertLess(sample["worker_budget_at_break_even"], 0)
                continue
            rates = dict(lead=(1, 4), sol=(f, 4*f), luna=(f, 4*f))
            repriced = score.report(self.data, rates, "final", True)
            trial = repriced["mean"] if key == "mean" else repriced["pairs"][key]
            self.assertAlmostEqual(trial["team"]["cost"], trial["solo"]["cost"])

    def test_free_models_have_no_percent_savings(self):
        self.rates = {k: (0, 0) for k in score.MODELS}
        totals = self.run_study()["mean"]
        self.assertIsNone(totals["change_percent"]["cost"])
        self.assertIsNone(totals["common_worker_fraction_at_break_even"])

    def test_mismatched_source_counts_are_rejected(self):
        broken = copy.deepcopy(self.data)
        broken["pairs"][0]["arms"][0]["phases"][0]["participants"][0]["input"] += 1
        with self.assertRaises(AssertionError):
            score.report(broken, self.rates, "final")


if __name__ == "__main__":
    unittest.main()
