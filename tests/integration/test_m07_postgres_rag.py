"""Real PostgreSQL retrieval and RAG boundary tests; generator is a test double."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4
import unittest
import psycopg
from psycopg import sql
from projects.persian_knowledge_engine.store import KnowledgeStore
from projects.persian_knowledge_engine.rag import RAGEngine,Answer,Claim

class GeometryFixture:
    def embed_documents(self,texts): return [self.embed_query(t) for t in texts]
    def embed_query(self,text): return [1.,0.,0.] if "return" in text else [0.,1.,0.]

class PersistentRAGTests(unittest.TestCase):
    def setUp(self):
        self.dsn=os.environ["M06_PG_DSN"]
        self.schema="test_m07_"+uuid4().hex
        self.store=KnowledgeStore(self.dsn,GeometryFixture(),"geometry-test",3,self.schema)
        self.store.initialize()
        self.temp=TemporaryDirectory()
        self.path=Path(self.temp.name)/"policy.txt"
    def tearDown(self):
        self.temp.cleanup()
        with psycopg.connect(self.dsn) as c:
            c.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(self.schema)))
    def put(self,tenant,source,version,body,acl="public"):
        self.path.write_text(body,encoding="utf-8")
        self.store.ingest(self.path,tenant,source,version,acl)
    def test_scoped_retrieval_citations_and_freshness(self):
        self.put("a","returns",1,"return in seven days")
        self.put("b","returns",1,"return in ninety days")
        self.put("a","private",1,"return in ninety days","internal")
        self.put("a","returns",2,"return in ten days")
        def generate(q,rows):
            self.assertEqual(len(rows),1)
            r=rows[0]
            self.assertEqual(r["version"],2)
            self.assertIn("ten",r["text"])
            return Answer(claims=[Claim(text="ten days",source_id=r["id"],quote="ten days")])
        result=RAGEngine(self.store,generate).ask_with_evidence("return","a")
        self.assertFalse(result.answer.abstained)
        self.assertEqual(result.citations[0].source,"returns")
        self.assertEqual(result.citations[0].version,2)
        self.assertEqual(result.citations[0].quote_start,10)
        self.assertEqual(result.citations[0].quote_end,18)
        self.store.delete("a","returns",3)
        self.assertTrue(RAGEngine(self.store,generate).ask("return","a").abstained)
    def test_unknown_id_from_generator_abstains(self):
        self.put("a","returns",1,"return in seven days")
        self.put("b","returns",1,"return in ninety days")
        foreign=self.store.search("return","b")[0]["id"]
        def generate(q,rows):
            return Answer(claims=[Claim(text="ninety days",source_id=foreign,quote="ninety days")])
        result=RAGEngine(self.store,generate).ask_with_evidence("return","a")
        self.assertTrue(result.answer.abstained)
        self.assertEqual(result.citations,[])
