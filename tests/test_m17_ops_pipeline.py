import unittest

from projects.agentops_studio.pipeline import dashboard, demo, feedback_summary, instrument, promotion
from projects.agentops_studio.window import Outcome


class AgentOpsPipelineTest(unittest.TestCase):
    def test_trace_correlates_children_and_omits_raw_text(self):
        outcome, spans = instrument({"lookup":lambda: "raw example", "format":lambda: None},
                                    version="v2")
        self.assertEqual(len(spans), 2)
        self.assertTrue(all(x.trace_id == outcome.request_id for x in spans))
        self.assertEqual(len({x.parent_id for x in spans}), 1)
        self.assertEqual(len({x.span_id for x in spans}), 2)
        self.assertNotIn("raw example", str(spans))

    def test_failed_node_and_not_run_sibling(self):
        def fail():
            raise ValueError("private message")
        result, spans = instrument({"lookup":fail, "format":lambda: self.fail("must not execute")},
                                   version="v1")
        self.assertEqual(result.status, "error")
        self.assertEqual([x.node for x in spans], ["lookup"])
        self.assertNotIn("private message", str(spans))

    def test_window_does_not_double_count_boundary(self):
        rows = [(0, Outcome("a","ok",1)), (10, Outcome("b","timeout",1))]
        self.assertEqual(dashboard(rows,start=0,end=10,min_samples=1)["good_ratio"],1)
        self.assertEqual(dashboard(rows,start=10,end=20,min_samples=1)["good_ratio"],0)

    def test_feedback_no_unreviewed_or_raw_rows(self):
        data = [{"failure":"missing_evidence","approved":True,"text":"not included"},
                {"failure":"unavailable","approved":False}]
        self.assertEqual(feedback_summary(data), {"unknown-policy":1})

    def test_promotion_gates(self):
        b = dict(a=True,b=False,c=True,d=True)
        self.assertEqual(promotion(b,b|dict(a=False,b=True),approved=True),"regression")
        self.assertEqual(promotion(b,b|dict(b=True),approved=False),"awaiting_review")
        self.assertEqual(promotion(b,b|dict(b=True),approved=True),"eligible_for_reviewed_promotion")
        self.assertEqual(promotion(b,dict(a=True,e=True),approved=True),"insufficient_holdout")

    def test_demo_expected_signals(self):
        result = demo()
        self.assertEqual(result["window"]["state"],"breach")
        self.assertEqual(result["failed_nodes"],["lookup"])
        self.assertEqual(result["promotion"],"awaiting_review")
