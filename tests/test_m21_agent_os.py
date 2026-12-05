from concurrent.futures import ThreadPoolExecutor
import unittest

from projects.agent_os.service import Authority, FIXTURE, build_graph, handle


class AgentOSAcceptanceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = build_graph(FIXTURE)

    def test_scoped_evidence_and_no_evidence(self):
        for tenant,citation in [("studio-a","A1"),("studio-b","B1")]:
            result,audit = handle(self.graph,Authority(tenant),question="hours")
            self.assertEqual((result["status"],result["citation"]),("answered",citation))
            self.assertEqual(set(audit),{"id","decision"})
        result,_ = handle(self.graph,Authority("other"),question="hours")
        self.assertEqual(result,dict(status="abstained",quote=None,citation=None))

    def test_style_or_approval_does_not_grant_authority(self):
        result,_ = handle(self.graph,Authority("studio-a"),question="hours",mode="draft",
                          approved=True,preferred_style="brief")
        self.assertEqual(result,dict(status="denied",quote=None,citation=None))
        allowed = Authority("studio-a",True)
        proposed,_ = handle(self.graph,allowed,question="hours",mode="draft")
        draft,_ = handle(self.graph,allowed,question="hours",mode="draft",approved=True)
        self.assertEqual(proposed["status"],"awaiting_review")
        self.assertEqual(draft["status"],"draft_only")

    def test_bounded_parallel_synthetic_regression(self):
        with ThreadPoolExecutor(max_workers=2) as pool:
            rows = list(pool.map(lambda i:handle(self.graph,Authority("studio-a" if i%2 else "studio-b"),
                                               question="hours"), range(12)))
        self.assertEqual([row[0]["citation"] for row in rows],["B1","A1"]*6)
        self.assertEqual(len({row[1]["id"] for row in rows}),12)

    def test_ambiguous_evidence_is_rejected(self):
        with self.assertRaises(ValueError):
            build_graph(FIXTURE + FIXTURE)
