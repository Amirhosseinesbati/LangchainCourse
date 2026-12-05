"""Fair fixture comparisons and safe fan-in for the M12 seed project."""
import unittest

from projects.researchteam_ai.lab import build, combine, report

class ResearchTeamTests(unittest.TestCase):
    def test_quality_cost_tradeoffs_share_cases(self):
        results = report()
        single, team = results["single_worker"], results["fan_out"]
        self.assertEqual([r["question"] for r in single], [r["question"] for r in team])
        self.assertEqual([r["exact_sources"] for r in single], [False, True, True])
        self.assertEqual([r["exact_sources"] for r in team], [True, True, True])
        self.assertEqual([r["lookups"] for r in single], [1, 1, 1])
        self.assertEqual([r["lookups"] for r in team], [2, 1, 2])
        self.assertEqual(results["single_equal_budget"], team)
        self.assertFalse(results["without_quality"][0]["exact_sources"])
        self.assertFalse(results["without_cost"][1]["exact_sources"])

    def test_no_scope_and_repeated_scope(self):
        app = build()
        empty = app.invoke({"question":"overlap","scopes":[]})
        self.assertEqual(empty["hits"], [])
        self.assertEqual(empty["requested"], [])
        repeated = app.invoke({"question":"overlap","scopes":["cost","cost"]})
        self.assertEqual(repeated["requested"], ["cost"])
        self.assertEqual([hit["source"] for hit in repeated["hits"]], ["C1"])

    def test_reducer_is_order_independent_and_rejects_conflict(self):
        a = {"scope":"quality","source":"Q1","quote":"A"}
        b = {"scope":"cost","source":"C1","quote":"B"}
        self.assertEqual(combine([a],[b]), combine([b],[a]))
        self.assertEqual(combine([a],[a]), [a])
        with self.assertRaises(ValueError):
            combine([a],[dict(a,quote="changed")])
