"""Fast source gate; actual isolated kernels are checked in media workflow."""
import ast
import json
from pathlib import Path
import unittest


class NotebookIndependenceTests(unittest.TestCase):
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
