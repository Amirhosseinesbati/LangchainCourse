"""These corpus invariants use only stdlib; M13 SDK tests run separately."""
from dataclasses import replace
import unittest

from projects.deepresearch_engine.research import DEFAULT_CORPUS, research, verify_citations


class DeepResearchTests(unittest.TestCase):
    def test_exact_citations_and_deduplication(self):
        report = research(["budget", "retrieval", "budget"], 2)
        self.assertEqual((report["status"], report["lookup_count"]), ("complete", 2))
        self.assertEqual({row["source"] for row in report["claims"]}, {"COURSE-01", "COURSE-02"})
        verify_citations(report)

    def test_missing_evidence_consumes_budget(self):
        report = research(["unknown", "review"], 1)
        self.assertEqual(report["status"], "incomplete")
        self.assertEqual(report["lookup_count"], 1)
        self.assertEqual(report["claims"], [])
        self.assertEqual(report["gaps"], [{"topic":"unknown","reason":"no_evidence"},
                                           {"topic":"review","reason":"budget"}])

    def test_rejects_misattribution_and_ambiguous_source(self):
        report = research(["budget"], 1)
        report["claims"][0]["quote"] = "Unvalidated paraphrase"
        with self.assertRaises(ValueError):
            verify_citations(report)
        duplicate = replace(DEFAULT_CORPUS[0], topic="different")
        with self.assertRaises(ValueError):
            research(["budget"], 1, (*DEFAULT_CORPUS, duplicate))

    def test_invalid_budget_and_empty_plan(self):
        for invalid in (-1, 21, True):
            with self.assertRaises(ValueError):
                research(["budget"], invalid)
        with self.assertRaises(ValueError):
            research([], 1)
