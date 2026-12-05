"""Acceptance checks for independent M06 lessons (offline cells only)."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules/M06-indexing"

class M06DraftTests(unittest.TestCase):
    def test_all_remaining_labs_and_material_sources_exist_and_execute(self):
        for number in range(2, 9):
            with self.subTest(lesson=number):
                units = list(MODULE.glob(f"M06.{number:02d}-*"))
                self.assertEqual(len(units), 1)
                unit = units[0]
                for file in ("README.md", "notes.fa.md", "lesson-plan.md", "references.md", "teacher-guide.md", "exercises.md", "solutions.md", "slides/lecture.json", "notebooks/lab.ipynb"):
                    self.assertTrue((unit/file).is_file(), str(unit/file))
                nb = json.loads((unit/"notebooks/lab.ipynb").read_text(encoding="utf-8"))
                self.assertTrue(nb["metadata"]["course"]["standalone"])
                namespace = {}
                with contextlib.redirect_stdout(io.StringIO()):
                    for cell in nb["cells"]:
                        if cell["cell_type"] == "code" and "skip-execution" not in cell.get("metadata", {}).get("tags", []):
                            exec(compile("".join(cell["source"]), cell["id"], "exec"), namespace)
                self.assertTrue(namespace.get("offline_checks_passed"))
    def test_project_contract(self):
        self.assertTrue((MODULE/"project"/"README.md").is_file())
        nb = json.loads((MODULE/"project"/"notebooks"/"lab.ipynb").read_text(encoding="utf-8"))
        namespace = {}
        with contextlib.redirect_stdout(io.StringIO()):
            for cell in nb["cells"]:
                if cell["cell_type"] == "code" and "skip-execution" not in cell.get("metadata", {}).get("tags", []):
                    exec(compile("".join(cell["source"]), cell["id"], "exec"), namespace)
        self.assertTrue(namespace.get("offline_checks_passed"))
