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


class M02NotebooksTests(unittest.TestCase):
    def test_eight_notebooks_execute_offline(self):
        root = Path(__file__).resolve().parents[1]
        notebooks = sorted((root / 'modules/M02-llm-foundations').glob('M02.*/notebooks/lab.ipynb'))
        self.assertEqual(len(notebooks), 8)
        for path in notebooks:
            with self.subTest(notebook=path.parent.parent.name):
                notebook = json.loads(path.read_text(encoding='utf-8'))
                ns = {}
                with patch.object(sys, 'path', sys.path.copy()), contextlib.redirect_stdout(io.StringIO()):
                    for cell in notebook['cells']:
                        if cell['cell_type'] == 'code':
                            self.assertEqual(cell['outputs'], [])
                            result = eval(compile(''.join(cell['source']), cell['id'], 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT), ns)
                            if inspect.iscoroutine(result):
                                asyncio.run(result)
