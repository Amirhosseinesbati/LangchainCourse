"""Pure tests for the reusable M06 project (no paid services)."""
import tempfile
import unittest
from pathlib import Path
from projects.persian_knowledge_engine.core import parse_file, chunk_sections, rank_bm25, rrf, evaluate, change_action, Conflict

class KnowledgeEngineTests(unittest.TestCase):
    def test_ingest_real_utf8_csv_and_preserve_provenance(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"fees.csv"
            p.write_text('service,price\n"return, local",0\n',encoding="utf-8")
            sections=parse_file(p)
            self.assertEqual(sections[0].locator,"row:1")
            self.assertIn("return, local",sections[0].text)
            chunks=chunk_sections(sections,tenant="a",source="fees",size=20,overlap=4)
            self.assertEqual(chunks,chunk_sections(sections,tenant="a",source="fees",size=20,overlap=4))
            for c in chunks:
                self.assertEqual(c.text,sections[0].text[c.start:c.start+len(c.text)])
            self.assertNotEqual(chunks[0].id,chunk_sections(sections,tenant="b",source="fees",size=20,overlap=4)[0].id)

    def test_invalid_input_fails_instead_of_silently_discarding(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"bad.txt"; p.write_bytes(b"\xff")
            with self.assertRaises(UnicodeDecodeError): parse_file(p)
            p.write_text("   ",encoding="utf-8")
            with self.assertRaises(ValueError): parse_file(p)

    def test_version_conflict_and_tombstone(self):
        self.assertEqual(change_action(None,1,"a",False),"write")
        self.assertEqual(change_action((1,"a",False),1,"a",False),"skip")
        with self.assertRaises(Conflict): change_action((1,"a",False),1,"b",False)
        with self.assertRaises(Conflict): change_action((2,"deleted",True),1,"a",False)
        self.assertEqual(change_action((2,"deleted",True),3,"a",False),"write")

    def test_search_and_fusion(self):
        docs={"a":"ضمانت باتری دوازده ماه","b":"ارسال تهران","c":"مرجوعی کالا"}
        self.assertEqual(rank_bm25("ضمانت باتري",docs,3),["a"])
        self.assertEqual(rank_bm25("هواپیما",docs,3),[])
        self.assertEqual(rrf([["a","b","b"],["b","c"]],1),["b"])

    def test_metrics_rank_cutoff_and_dedup(self):
        self.assertEqual(evaluate(["a","a","b"],{"a","b"},2),{"precision":.5,"recall":.5,"mrr":1.})
        with self.assertRaises(ValueError): evaluate([],set(),2)
