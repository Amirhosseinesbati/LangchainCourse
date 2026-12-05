import unittest
from projects.research_reproduction_lab.report import evidence


class ResearchReportTest(unittest.TestCase):
    def test_repeatable_paired_fixture_and_budget(self):
        first=evidence()
        self.assertEqual(first,evidence())
        self.assertEqual(first["improvement"],1)
        self.assertEqual(first["regression"],0)
        self.assertEqual(first["budget"]["top_k"],1)
        self.assertEqual(len(first["corpus_hash"]),64)
