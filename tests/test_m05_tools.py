import json
import unittest
from shared.m05_tools import ToolPilot, run_loop, select_tools, ProtocolError


class ToolPilotTests(unittest.TestCase):
    def setUp(self):
        self.pilot = ToolPilot()
        self.addCleanup(self.pilot.close)

    def test_read_only_lookup(self):
        r = self.pilot.dispatch("viewer", "read_stock", {"sku":"BOOK"}, "c1")
        self.assertEqual(r, {"ok":True,"data":{"sku":"BOOK","quantity":3}})

    def test_unknown_tool_denied(self):
        self.assertEqual(self.pilot.dispatch("admin","eval",{},"c1")["error_code"],"unknown_tool")

    def test_invalid_args_denied(self):
        for args in [{"sku":True},{"sku":"BOOK","sql":"DROP"},{"sku":"x"*100}]:
            self.assertEqual(self.pilot.dispatch("viewer","read_stock",args,"c1")["error_code"],"invalid_arguments")

    def test_viewer_cannot_mutate(self):
        r = self.pilot.dispatch("viewer","reserve_stock",{"sku":"BOOK","quantity":1},"c1",approved=True)
        self.assertEqual(r["error_code"],"forbidden")
        self.assertEqual(self.pilot.quantity("BOOK"),3)

    def test_operator_requires_approval(self):
        r = self.pilot.dispatch("operator","reserve_stock",{"sku":"BOOK","quantity":1},"c1")
        self.assertEqual(r["error_code"],"approval_required")
        self.assertEqual(self.pilot.quantity("BOOK"),3)

    def test_replay_same_call_does_not_repeat_write(self):
        args = {"sku":"BOOK","quantity":1}
        first = self.pilot.dispatch("operator","reserve_stock",args,"c1",approved=True)
        second = self.pilot.dispatch("operator","reserve_stock",args,"c1",approved=True)
        self.assertTrue(first["ok"])
        self.assertEqual(first,second)
        self.assertEqual(self.pilot.quantity("BOOK"),2)

    def test_conflicting_call_id_rejected(self):
        self.pilot.dispatch("operator","reserve_stock",{"sku":"BOOK","quantity":1},"c1",approved=True)
        r = self.pilot.dispatch("operator","reserve_stock",{"sku":"BOOK","quantity":2},"c1",approved=True)
        self.assertEqual(r["error_code"],"call_conflict")
        self.assertEqual(self.pilot.quantity("BOOK"),2)

    def test_invalid_quantity_and_insufficient_stock(self):
        for q in [True,0,-1]:
            self.assertEqual(self.pilot.dispatch("operator","reserve_stock",{"sku":"BOOK","quantity":q},"c1",approved=True)["error_code"],"invalid_arguments")
        self.assertEqual(self.pilot.dispatch("operator","reserve_stock",{"sku":"BOOK","quantity":4},"c2",approved=True)["error_code"],"insufficient_stock")
        self.assertEqual(self.pilot.quantity("BOOK"),3)

    def test_document_allowlist(self):
        self.assertTrue(self.pilot.dispatch("viewer","read_policy",{"document":"returns"},"c1")["ok"])
        self.assertFalse(self.pilot.dispatch("viewer","read_policy",{"document":"../.env"},"c2")["ok"])

    def test_dynamic_selection_is_not_authorization(self):
        self.assertNotIn("reserve_stock",select_tools("viewer","reserve"))
        self.assertIn("reserve_stock",select_tools("operator","reserve"))

    def test_loop_correlates_multiple_calls(self):
        def model(messages):
            if len(messages)==1:
                return {"calls":[{"id":"a","name":"read_stock","args":{"sku":"BOOK"}},{"id":"b","name":"read_policy","args":{"document":"returns"}}]}
            self.assertEqual([m["tool_call_id"] for m in messages if m["role"]=="tool"],["a","b"])
            return {"text":"done","calls":[]}
        result = run_loop(model,self.pilot,"viewer","question",max_rounds=2)
        self.assertEqual(result["status"],"completed")
        self.assertEqual(result["text"],"done")

    def test_loop_budget(self):
        result=run_loop(lambda _:{"calls":[{"id":"a","name":"read_stock","args":{"sku":"BOOK"}}]},self.pilot,"viewer","question",max_rounds=1)
        self.assertEqual(result["status"],"round_limit")

    def test_duplicate_ids_rejected_before_execution(self):
        call={"id":"a","name":"read_stock","args":{"sku":"BOOK"}}
        with self.assertRaises(ProtocolError):
            run_loop(lambda _:{"calls":[call,call]},self.pilot,"viewer","question")
