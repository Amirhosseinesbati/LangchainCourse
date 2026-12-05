import unittest

from projects.agentops_studio.window import Outcome, summarize


class OutcomeSLITest(unittest.TestCase):
    def test_slow_success_and_fast_timeout_both_count_as_bad(self):
        rows = [Outcome("x","ok",100), Outcome("y","timeout",250), Outcome("z","ok",900)]
        got = summarize(rows, min_samples=3)
        self.assertEqual(got["timeouts"], 1)
        self.assertEqual(got["good_ratio"], 1/3)
        self.assertEqual(got["p95_ms"], 900)
        self.assertEqual(got["state"], "breach")

    def test_duplicate_and_conflict(self):
        row = Outcome("x","ok",100)
        self.assertEqual(summarize([row,row], min_samples=1)["requests"], 1)
        with self.assertRaises(ValueError):
            summarize([row,Outcome("x","error",100)])

    def test_no_data_not_green_and_small_not_green(self):
        self.assertEqual(summarize([])["state"], "no_data")
        self.assertEqual(summarize([Outcome("x","ok",1)])["state"], "insufficient_data")

    def test_bad_values_rejected(self):
        with self.assertRaises(ValueError):
            summarize([Outcome("x","ok",float("nan"))])
