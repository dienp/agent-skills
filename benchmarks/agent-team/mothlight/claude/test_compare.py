import unittest

import compare


class CompareTest(unittest.TestCase):
    def setUp(self):
        self.data = compare.load()
        self.rates = self.data["usd_per_million"]
        self.solo, self.pair = self.data["builds"]["solo"], self.data["builds"]["pair"]

    def test_recorded_cost(self):
        self.assertAlmostEqual(compare.total(self.solo, self.rates), 4.7745, places=3)
        self.assertAlmostEqual(compare.total(self.pair, self.rates), 5.2566, places=3)

    def test_only_the_lead_lost_its_cache(self):
        worker = self.pair["participants"][1]
        for person in [*self.solo["participants"], worker]:
            self.assertAlmostEqual(compare.cost(person, self.rates),
                                   compare.cost(person, self.rates, expiry=False), places=6)
        lead = self.pair["participants"][0]
        written = compare.tokens(lead)["cache_write"]
        kept = sum(row["cache_write"] for row in compare.adjusted(lead, expiry=False))
        self.assertEqual(written - kept, 92_622)

    def test_adjustments_keep_context_and_output(self):
        for build in (self.solo, self.pair):
            for person in build["participants"]:
                before = compare.calls(person)
                start = compare.context(before[0])
                for options, removed in (({"expiry": False}, 0), ({"warm_start": False}, 0),
                                         ({"startup": False}, start), ({"expiry": False, "startup": False}, start)):
                    for old, new in zip(before, compare.adjusted(person, **options)):
                        self.assertEqual(old["output"], new["output"])
                        self.assertGreaterEqual(min(new.values()), 0)
                        self.assertLessEqual(abs(compare.context(old) - compare.context(new) - removed), 4)


if __name__ == "__main__":
    unittest.main()
