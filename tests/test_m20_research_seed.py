import unittest

from projects.research_reproduction_lab.benchmark import compare, rank


class ResearchSeedTest(unittest.TestCase):
    def test_paired_results_stay_on_same_toy_queries(self):
        report = compare()
        self.assertEqual(report["n"],3)
        self.assertEqual(report["baseline_hit_at_1"],2/3)
        self.assertEqual(report["alias_hit_at_1"],1)
        self.assertEqual(len(report["rows"]),3)

    def test_ties_have_stable_order(self):
        self.assertEqual(rank("نامرتبط",normalize_aliases=False),["hours","loan","reading"])
