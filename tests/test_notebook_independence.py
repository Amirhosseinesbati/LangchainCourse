"""Fast source gate; actual isolated kernels are checked in media workflow."""
import ast
import json
from pathlib import Path
import unittest


class NotebookIndependenceTests(unittest.TestCase):
    def test_curriculum_and_lesson_notebooks_agree(self):
        root = Path(__file__).resolve().parents[1]

        def units(relative_path):
            data = json.loads((root / relative_path).read_text(encoding="utf-8"))
            return {unit["id"]: unit for module in data["modules"] for unit in module["units"]}

        curriculum = units("docs/curriculum.yaml")
        planned = units("docs/detailed-plans/lesson-plans.json")
        self.assertEqual(len(curriculum), 149)
        self.assertEqual(curriculum.keys(), planned.keys())
        actual = {
            path.relative_to(root).as_posix()
            for path in (root / "modules").glob("M*/M*.*/notebooks/lab.ipynb")
        }
        self.assertEqual(len(actual), 149)
        self.assertEqual(actual, {unit["notebook"] for unit in curriculum.values()})
        for unit_id, lesson in planned.items():
            with self.subTest(unit=unit_id):
                entry = curriculum[unit_id]
                for field in ("notebook", "track", "prerequisites"):
                    self.assertEqual(lesson[field], entry[field])
                self.assertIn(lesson["track"], {"core", "advanced", "research"})
                path = root / lesson["notebook"]
                self.assertTrue(path.parent.parent.name.startswith(unit_id + "-"))
                for prerequisite in lesson["prerequisites"]:
                    self.assertIn(prerequisite, planned)
                    self.assertLess(prerequisite, unit_id)
                    if lesson["track"] == "core":
                        self.assertEqual(planned[prerequisite]["track"], "core")

    def test_existing_lesson_notebooks_are_independent(self):
        root=Path(__file__).resolve().parents[1]
        paths=sorted((root/"modules").glob("M*/M*.*/notebooks/*.ipynb"))
        self.assertGreaterEqual(len(paths),34)
        for path in paths:
            with self.subTest(path=path.parent.parent.name):
                nb=json.loads(path.read_text(encoding="utf-8"))
                self.assertTrue(nb["metadata"]["course"]["standalone"])
                self.assertEqual(nb["metadata"]["course"]["live_default"],False)
                for cell in nb["cells"]:
                    if cell["cell_type"]=="markdown":
                        source="".join(cell["source"])
                        self.assertIn('dir="rtl"',source)
                        self.assertIn("text-align: right",source)
                codes=[c for c in nb["cells"] if c["cell_type"]=="code"]
                tags=[c.get("metadata",{}).get("tags",[]) for c in codes]
                for t in tags:
                    if "requires-live-model" in t or "requires-network" in t:
                        self.assertIn("skip-execution",t)
                self.assertGreaterEqual(len(codes),3)
                for c in codes:
                    src="".join(c["source"])
                    self.assertNotIn("sys.path",src)
                    self.assertNotIn("RUN_LIVE",src)
                    self.assertNotIn("RUN_WEB",src)
                    # No live credentials may enter executed offline cells.
                    if "AVALAI_API_KEY" in src:
                        self.assertIn("skip-execution",c.get("metadata",{}).get("tags",[]))
                    self.assertEqual(c["outputs"],[])
                    self.assertIsNone(c["execution_count"])
                    for node in ast.walk(ast.parse(src)):
                        if isinstance(node,ast.Import):
                            names=[n.name for n in node.names]
                        elif isinstance(node,ast.ImportFrom):
                            self.assertEqual(node.level,0)
                            names=[node.module or ""]
                        else:
                            continue
                        self.assertFalse(any(n.split(".")[0] in {"shared","modules","scripts"} for n in names))
