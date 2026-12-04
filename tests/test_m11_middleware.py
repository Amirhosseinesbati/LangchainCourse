"""M11 offline runtime contracts and write-side invariants."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from projects.supportdesk_runtime.desk import Actor, Conflict, Desk

MODULE = Path(__file__).resolve().parents[1] / "modules/M11-agent-middleware"


class MiddlewareTests(unittest.TestCase):
    def test_eight_independent_labs(self):
        paths = sorted(MODULE.glob("M11.*/notebooks/lab.ipynb"))
        self.assertEqual(len(paths), 8)
        for path in paths:
            with self.subTest(lab=path.parent.parent.name):
                cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
                source = "\n\n".join("".join(c["source"]) for c in cells
                                     if c["cell_type"] == "code" and
                                     "skip-execution" not in c["metadata"].get("tags", []))
                with TemporaryDirectory() as work:
                    actual = subprocess.run(
                        [sys.executable, "-I", "-c", source+"\nassert offline_checks_passed\n"],
                        cwd=work, capture_output=True, text=True, timeout=35)
                self.assertEqual(actual.returncode, 0, actual.stderr)

    def test_isolation_validation_and_denial(self):
        with TemporaryDirectory() as tmp:
            desk = Desk(Path(tmp)/"desk.sqlite")
            alice, review = Actor("a"), Actor("a", reviewer=True)
            self.assertEqual(desk.propose(alice, "1", "x", "check"), "pending")
            self.assertEqual(desk.notes(alice), [])
            with self.assertRaises(PermissionError):
                desk.review(alice, "1", approve=True)
            with self.assertRaises(KeyError):
                desk.review(Actor("b", reviewer=True), "1", approve=True)
            with self.assertRaises(Conflict):
                desk.propose(alice, "1", "x", "different note")
            with self.assertRaises(ValueError):
                desk.review(review, "1", approve="false")
            self.assertEqual(desk.review(review, "1", approve=False), "rejected")
            with self.assertRaises(Conflict):
                desk.review(review, "1", approve=True)
            self.assertEqual(desk.notes(alice), [])

    def test_concurrent_replay_and_restart(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/"desk.sqlite"
            desk = Desk(path)
            author, reviewer = Actor("a"), Actor("a", reviewer=True)
            desk.propose(author, "1", "ticket", "note")
            with ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(lambda _: desk.review(reviewer, "1", approve=True), range(2)))
            self.assertEqual(results, ["applied", "applied"])
            restored = Desk(path)
            self.assertEqual(restored.notes(author), [("ticket", "note")])
            self.assertEqual(restored.notes(Actor("b")), [])

    def test_real_agent_can_only_propose_then_human_applies(self):
        from langchain_core.messages import AIMessage, ToolMessage
        from projects.supportdesk_runtime.agent import build_agent

        from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel

        class Fixture(FakeMessagesListChatModel):
            def bind_tools(self, tools, **kwargs):
                if [item.name for item in tools] != ["propose_note"]:
                    raise AssertionError("The model must only see the proposal tool")
                return self

        model = Fixture(responses=[
            AIMessage(content="", tool_calls=[{
                "name":"propose_note", "args":{"ticket":"ticket","note":"pending review"}, "id":"call-1",
            }]),
            AIMessage(content="A proposal was created"),
        ])
        with TemporaryDirectory() as tmp:
            desk = Desk(Path(tmp)/"desk.sqlite")
            actor = Actor("a")
            agent = build_agent(model, desk, new_request_id=lambda: "1")
            result = agent.invoke(
                {"messages":[{"role":"user","content":"Please add a support note."}]},
                context=actor,
            )
            event = next(msg for msg in result["messages"] if isinstance(msg, ToolMessage))
            self.assertEqual(json.loads(event.content), {"proposal_id":"1","status":"pending"})
            self.assertEqual(desk.notes(actor), [])
            self.assertEqual(desk.review(Actor("a", reviewer=True), "1", approve=True), "applied")
            self.assertEqual(desk.notes(actor), [("ticket", "pending review")])
