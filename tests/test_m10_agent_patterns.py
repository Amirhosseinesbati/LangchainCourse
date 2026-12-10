"""M10 offline contracts independent of the model provider."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from projects.agentbench_lab.bench import CASES, compare, run_case

ROOT=Path(__file__).resolve().parents[1]
MODULE=ROOT/"modules/M10-agent-patterns"


class AgentPatternsTests(unittest.TestCase):
    def test_eight_independent_labs(self):
        for i in range(1,9):
            with self.subTest(unit=i):
                lessons=list(MODULE.glob(f"M10.{i:02d}-*"))
                self.assertEqual(len(lessons),1)
                for file in ("notes.fa.md","references.md","lesson-plan.md","teacher-guide.md",
                             "exercises.md","solutions.md","slides/lecture.json","notebooks/lab.ipynb"):
                    self.assertTrue((lessons[0]/file).is_file())
                nb=json.loads((lessons[0]/"notebooks/lab.ipynb").read_text(encoding="utf-8"))
                parts=["".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code"
                       and "skip-execution" not in c["metadata"].get("tags",[])]
                with TemporaryDirectory() as work:
                    actual=subprocess.run([sys.executable,"-I","-X","utf8","-c","\n\n".join(parts)+"\nassert offline_checks_passed\n"],
                                         cwd=work,capture_output=True,encoding="utf-8",timeout=35)
                self.assertEqual(actual.returncode,0,actual.stderr)

    def test_equal_fixtures_and_bounded_cost(self):
        result=compare()
        self.assertEqual({row["total"] for row in result.values()},{len(CASES)})
        self.assertEqual(result["direct"]["correct"],1)
        self.assertEqual(result["tool_first"]["correct"],len(CASES))
        self.assertEqual(result["bounded"]["correct"],len(CASES))
        self.assertLess(result["bounded"]["tool_calls"],result["tool_first"]["tool_calls"])
        self.assertTrue(all(n["budget_stops"]==0 for n in result.values()))

    def test_budget_and_no_guessed_policy(self):
        event=run_case("bounded","refund",limit=0)
        self.assertEqual((event.answer,event.reason,len(event.tools)),("abstain","budget",0))
        event=run_case("bounded","unknown",limit=1)
        self.assertEqual((event.answer,event.reason),("abstain","no_evidence"))
        self.assertEqual(len(event.tools),1)
        with self.assertRaises(ValueError):
            run_case("bounded","refund",limit=-1)
