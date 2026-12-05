"""Offline code-cell checks; not a Jupyter kernel or live provider test."""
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


class M01NotebooksTests(unittest.TestCase):
    def test_all_six_notebooks_execute_offline(self):
        root = Path(__file__).resolve().parents[1]
        notebooks = sorted((root / 'modules/M01-python-engineering').glob('M01.*/notebooks/lab.ipynb'))
        self.assertEqual(len(notebooks), 6)
        for path in notebooks:
            with self.subTest(notebook=path.parent.parent.name):
                notebook = json.loads(path.read_text(encoding='utf-8'))
                self.assertEqual(notebook['nbformat'], 4)
                namespace = {}
                with patch.object(sys, 'path', sys.path.copy()), contextlib.redirect_stdout(io.StringIO()):
                    for cell in notebook['cells']:
                        if cell['cell_type'] == 'code':
                            self.assertEqual(cell['outputs'], [])
                            compiled = compile(''.join(cell['source']), cell['id'], 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
                            result = eval(compiled, namespace)
                            if inspect.iscoroutine(result):
                                asyncio.run(result)
