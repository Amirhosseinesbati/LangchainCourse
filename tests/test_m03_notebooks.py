import ast
import asyncio
import contextlib
import inspect
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch


class M03NotebooksTests(unittest.TestCase):
    def test_seven_notebooks_offline_even_with_live_environment(self):
        root = Path(__file__).resolve().parents[1]
        paths = sorted((root / "modules/M03-prompt-engineering").glob("M03.*/notebooks/lab.ipynb"))
        self.assertEqual(len(paths), 7)
        for path in paths:
            with self.subTest(path=path.name):
                nb = json.loads(path.read_text(encoding="utf-8"))
                ns = {}
                with patch.dict("os.environ", {"AVALAI_LIVE":"1","AVALAI_API_KEY":"fixture-only"}, clear=True), patch.object(sys, "path", sys.path.copy()), contextlib.redirect_stdout(io.StringIO()):
                    for cell in nb["cells"]:
                        if cell["cell_type"] == "code":
                            self.assertEqual(cell["outputs"], [])
                            compiled = compile("".join(cell["source"]), cell["id"], "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
                            if "skip-execution" in cell.get("metadata", {}).get("tags", []):
                                continue
                            result = eval(compiled, ns)
                            if inspect.iscoroutine(result):
                                asyncio.run(result)
                self.assertNotIn("RUN_LIVE", ns)
