import unittest

from compare import compare


def trial(seconds, **changes):
    return dict({"seconds": seconds, "leader_in": 300, "leader_out": 200,
                 "peak": 2, "workers": 3, "passed": True}, **changes)


class FleetComparison(unittest.TestCase):
    def test_paired_deltas_and_total_before_median(self):
        pairs = [
            {"standard": trial(100), "fleet": trial(50, leader_in=100)},
            {"standard": trial(20), "fleet": trial(25, leader_out=50)},
            {"standard": trial(80), "fleet": trial(72)},
        ]
        result = compare(pairs)
        self.assertAlmostEqual(result["fleet_time_saved_pct"]["median"], 10)
        self.assertEqual(result["fleet_time_saved_pct"]["min"], -25)
        self.assertEqual(result["fleet"]["leader_total"]["median"], 350)

    def test_failures_prevent_speed_claims(self):
        for mode in ("standard", "fleet"):
            pair = {"standard": trial(10), "fleet": trial(8)}
            pair[mode]["passed"] = False
            result = compare([pair])
            self.assertIsNone(result["fleet_time_saved_pct"])
            self.assertEqual(result[mode]["passed"], 0)

    def test_unknown_tokens_and_sequential_workers(self):
        result = compare([{"standard": trial(30, peak=0, workers=0),
                           "fleet": trial(20, peak=16, workers=24, leader_in=None)}])
        self.assertIsNone(result["fleet"]["leader_total"])
        self.assertEqual(result["fleet"]["leader_out"]["median"], 200)

    def test_reject_unpaired_or_invalid_data(self):
        for pairs in ([], [{"standard": trial(1)}]):
            with self.assertRaises(ValueError):
                compare(pairs)
        for run in (trial(0), trial(float("nan")), trial(1, peak=17, workers=18),
                    trial(2, workers=1), trial(1, leader_in=-1), trial(1, passed=1)):
            with self.assertRaises(ValueError):
                compare([{"standard": trial(10), "fleet": run}])
