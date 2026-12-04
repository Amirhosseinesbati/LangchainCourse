import contextlib
import io
import json
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch


class NotebookTemplateTests(unittest.TestCase):
    def test_default_run_all_stays_offline_even_with_live_environment(self):
        path = Path(__file__).resolve().parents[1] / 'templates/lesson/notebooks/lab.ipynb'
        notebook = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual(notebook['nbformat'], 4)
        output = io.StringIO()
        namespace = {}
        with patch.dict(os.environ, {'AVALAI_LIVE': '1', 'AVALAI_API_KEY': 'test-only'}, clear=True):
            with patch.object(sys, 'path', sys.path.copy()), contextlib.redirect_stdout(output):
                for cell in notebook['cells']:
                    if cell['cell_type'] == 'code':
                        self.assertEqual(cell['outputs'], [])
                        exec(compile(''.join(cell['source']), cell['id'], 'exec'), namespace)
        self.assertFalse(namespace['cfg'].live)
        self.assertIn('OFFLINE FIXTURE:', output.getvalue())
        self.assertIn('Live call skipped; no API request.', output.getvalue())
        self.assertNotIn('test-only', output.getvalue())
