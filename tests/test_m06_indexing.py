"""Regression checks for M06.01 using the actual independent notebook."""
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "modules/M06-indexing/M06.01-ir-knowledge-pipeline/notebooks/lab.ipynb"


class IndexingLabTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        nb = json.loads(LAB.read_text(encoding="utf-8"))
        cls.ns = {}
        with contextlib.redirect_stdout(io.StringIO()):
            for cell in nb["cells"]:
                if cell["cell_type"] == "code" and "skip-execution" not in cell.get("metadata", {}).get("tags", []):
                    exec(compile("".join(cell["source"]), cell["id"], "exec"), cls.ns)

    def test_exact_lookup_and_relevance(self):
        search = self.ns["search"]
        self.assertEqual(search("مرجوعی کالا", 2)[0][0], "returns")
        self.assertEqual(search("ضمانت باتری", 2)[0][0], "warranty")

    def test_unknown_query_does_not_invent_hits(self):
        self.assertEqual(self.ns["search"]("هواپیما", 3), [])
        self.assertEqual(self.ns["search"]("", 3), [])

    def test_normalization_and_persian_forms(self):
        tokenize = self.ns["tokenize"]
        self.assertEqual(tokenize("كالا"), tokenize("کالا"))
        self.assertEqual(tokenize("می‌شود"), tokenize("می شود"))

    def test_recall_and_precision_use_rank_cutoff(self):
        score = self.ns["metrics"](["returns", "delivery"], {"returns", "warranty"}, 2)
        self.assertEqual(score, {"precision": .5, "recall": .5})
        self.assertEqual(self.ns["metrics"]([], {"returns"}, 2), {"precision":0., "recall":0.})

    def test_metadata_preserves_raw_source(self):
        docs = self.ns["documents"]
        self.assertEqual(len({d.id for d in docs}), len(docs))
        self.assertTrue(all(d.metadata["source"] and d.page_content for d in docs))
