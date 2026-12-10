"""Offline execution from clean directories, including notebook top-level await."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules/M12-multi-agent"
RUNNER = """
import ast, asyncio, inspect, json, sys
from pathlib import Path
namespace = {"__name__":"__main__"}
for c in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["cells"]:
    if c["cell_type"] == "code" and "skip-execution" not in c["metadata"].get("tags", []):
        result = eval(compile("".join(c["source"]), sys.argv[1], "exec",
                              flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT), namespace)
        if inspect.iscoroutine(result):
            asyncio.run(result)
assert namespace["offline_checks_passed"]
"""


class M12LessonTests(unittest.TestCase):
    def test_all_seven_labs_are_self_contained(self):
        notebooks = sorted(MODULE.glob("M12.*/notebooks/lab.ipynb"))
        self.assertEqual(len(notebooks), 7)
        for nb in notebooks:
            with self.subTest(unit=nb.parent.parent.name):
                for name in ("notes.fa.md", "slides/lecture.json", "teacher-guide.md",
                             "references.md", "exercises.md", "solutions.md", "lesson-plan.md"):
                    self.assertTrue((nb.parent.parent / name).is_file())
                with TemporaryDirectory() as work:
                    proc = subprocess.run([sys.executable, "-I", "-c", RUNNER, str(nb)], cwd=work,
                                          text=True, capture_output=True, timeout=30)
                self.assertEqual(proc.returncode, 0, proc.stderr)
