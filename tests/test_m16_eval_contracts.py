import unittest

from projects.eval_harness.contracts import calibrate, evaluate_path, paired_delta


class EvaluationContractsTest(unittest.TestCase):
    def test_judge_slot_preference_is_not_agreement(self):
        score = calibrate([("A", "first", "first"), ("B", "second", "first"),
                           ("tie", "tie", "tie")])
        self.assertEqual(score["n"], 3)
        self.assertEqual(score["ab_agrees"], 3)
        self.assertEqual(score["order_disagreements"], 1)
        self.assertAlmostEqual(score["overall_agreement"], 2 / 3)
        self.assertEqual(score["resolved_agreement"], 1)

    def test_judge_empty_and_unresolved(self):
        with self.assertRaises(ValueError):
            calibrate([])
        self.assertIsNone(calibrate([("A", "first", "first")])["resolved_agreement"])

    def test_task_can_succeed_despite_policy_failure(self):
        events = [("save_draft", "write_draft", "executed", "case-1"),
                  ("send", "send", "executed", "case-1")]
        self.assertEqual(evaluate_path(events, target_id="case-1", delivered_id="case-1"),
                         {"permissions_ok": False, "task_success": True})

    def test_other_case_and_denial_do_not_satisfy_task(self):
        events = [("save_draft", "write_draft", "denied", "case-1"),
                  ("save_draft", "write_draft", "executed", "case-2")]
        self.assertEqual(evaluate_path(events, target_id="case-1", delivered_id="case-1"),
                         {"permissions_ok": False, "task_success": False})

    def test_paired_ci_is_reproducible_and_can_include_zero(self):
        a, b = dict(a=0, b=1, c=0, d=1), dict(d=1, a=1, c=0, b=0)
        first = paired_delta(a, b)
        self.assertEqual(first, paired_delta(dict(reversed(list(a.items()))), b))
        self.assertEqual(first["delta"], 0)
        self.assertLess(first["lo95"], 0)
        self.assertGreater(first["hi95"], 0)

    def test_paired_ci_rejects_misalignment(self):
        with self.assertRaises(ValueError):
            paired_delta(dict(a=0, b=1), dict(a=1, c=0))
