"""M08 teaching regressions and WorkflowOS guarantees."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from langgraph.types import Command
from projects.workflow_os.workflow import build_workflow

ROOT=Path(__file__).resolve().parents[1]


def config(thread):
    return {"configurable": {"thread_id":thread}}


class LangGraphTests(unittest.TestCase):
    def test_eight_standalone_labs(self):
        for i in range(1,9):
            with self.subTest(unit=i):
                lessons=list((ROOT/"modules/M08-langgraph").glob(f"M08.{i:02d}-*"))
                self.assertEqual(len(lessons),1)
                for file in ("notes.fa.md","references.md","lesson-plan.md","teacher-guide.md",
                             "exercises.md","solutions.md","slides/lecture.json","notebooks/lab.ipynb"):
                    self.assertTrue((lessons[0]/file).is_file())
                nb=json.loads((lessons[0]/"notebooks/lab.ipynb").read_text(encoding="utf-8"))
                source="\n\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code")
                with TemporaryDirectory() as work:
                    proc=subprocess.run([sys.executable,"-I","-c",source+"\nassert offline_checks_passed\n"],
                                        cwd=work,capture_output=True,text=True,timeout=30)
                self.assertEqual(proc.returncode,0,proc.stderr)

    def test_review_approval_and_thread_isolation(self):
        ledger=set()
        app=build_workflow(ledger=ledger)
        a,b=config("a"),config("b")
        self.assertIn("__interrupt__",app.invoke({"request_id":"r-a","cents":10000},a))
        self.assertIn("__interrupt__",app.invoke({"request_id":"r-b","cents":20000},b))
        self.assertEqual(ledger,set())
        self.assertEqual(app.invoke(Command(resume=False),b)["status"],"rejected")
        self.assertEqual(app.invoke(Command(resume=True),a)["status"],"recorded")
        self.assertEqual(ledger,{"r-a"})
        self.assertEqual(app.get_state(b).values["request_id"],"r-b")

    def test_small_request_and_validation(self):
        app=build_workflow()
        result=app.invoke({"request_id":"small","cents":9999},config("small"))
        self.assertEqual(result["history"],["classified","auto-approved","recorded"])
        with self.assertRaises(ValueError):
            app.invoke({"request_id":"bad","cents":-1},config("bad"))
