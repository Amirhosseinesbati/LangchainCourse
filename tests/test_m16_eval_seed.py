import unittest
from pathlib import Path

from projects.eval_harness.harness import BASELINE, CANDIDATE, evaluate


class OfflineEvaluationTests(unittest.TestCase):
    def setUp(self):
        self.path = Path(__file__).resolve().parents[1]/"projects/eval_harness/cases.json"

    def test_exact_citation_does_not_make_an_incorrect_answer_grounded(self):
        report = evaluate(self.path,BASELINE,run_name="baseline")
        row = report["rows"][0]
        self.assertEqual(row["recall"],1.0)
        self.assertTrue(row["citations_valid"])
        self.assertFalse(row["strict_success"])
        self.assertEqual((report["strict_correct"],report["total"]),(1,3))

    def test_both_runs_share_exact_versioned_holdout(self):
        base = evaluate(self.path,BASELINE,run_name="baseline")
        improved = evaluate(self.path,CANDIDATE,run_name="candidate")
        self.assertEqual((base["dataset"],base["sha256"]),(improved["dataset"],improved["sha256"]))
        self.assertEqual((improved["strict_correct"],improved["total"]),(3,3))

    def test_results_missing_case_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(self.path,{"hours":CANDIDATE["hours"]},run_name="partial")

    def test_group_and_normalized_duplicate_leakage(self):
        from projects.eval_harness.harness import assert_separate_splits

        training = [{"group":"returns","question":"Return   POLICY"}]
        assert_separate_splits(training,[{"group":"hours","question":"Opening time?"}])
        for held in (
            [{"group":"returns","question":"Different wording?"}],
            [{"group":"other","question":"  return policy  "}],
        ):
            with self.assertRaises(ValueError):
                assert_separate_splits(training,held)
