"""Real PostgreSQL integration, deterministic geometric fixture only.
Not evidence of AvalAI or semantic quality.
"""
import os
import tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4
import unittest
import psycopg
from psycopg import sql
from projects.persian_knowledge_engine.core import Conflict
from projects.persian_knowledge_engine.store import KnowledgeStore

class FixtureEmbedding:
    def __init__(self): self.calls=0; self.fail=False
    def embed_documents(self,texts):
        self.calls+=1
        if self.fail: raise RuntimeError("controlled failure")
        return [self.embed_query(t) for t in texts]
    def embed_query(self,text): return [1.,0.,0.] if "return" in text else [0.,1.,0.]

class PostgresIntegration(unittest.TestCase):
    def setUp(self):
        self.dsn=os.environ["M06_PG_DSN"]
        self.schema="test_m06_"+uuid4().hex
        self.emb=FixtureEmbedding()
        self.store=KnowledgeStore(self.dsn,self.emb,"fixture-v1",3,self.schema)
        self.store.initialize()
        self.temp=tempfile.TemporaryDirectory()
        self.path=Path(self.temp.name)/"policy.txt"
        self.path.write_text("return within seven days",encoding="utf-8")
    def tearDown(self):
        self.temp.cleanup()
        with psycopg.connect(self.dsn) as conn:
            conn.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(self.schema)))
    def test_persistence_scope_version_and_failure(self):
        self.store.ingest(self.path,"a","policy",1)
        self.store.ingest(self.path,"b","policy",1)
        self.store.ingest(self.path,"a","private",1,"internal")
        before=self.emb.calls
        self.assertEqual(self.store.ingest(self.path,"a","policy",1)["status"],"skip")
        self.assertEqual(self.emb.calls,before)
        reopened=KnowledgeStore(self.dsn,self.emb,"fixture-v1",3,self.schema)
        for mode in ("sparse","dense","hybrid"):
            rows=reopened.search("return","a",mode=mode)
            self.assertEqual([r["source"] for r in rows],["policy"])
            self.assertEqual(rows[0]["version"],1)
        self.assertEqual({r["source"] for r in reopened.search("return","a",True)},{"policy","private"})
        self.path.write_text("return within ten days",encoding="utf-8")
        with self.assertRaises(Conflict): reopened.ingest(self.path,"a","policy",1)
        self.emb.fail=True
        with self.assertRaises(RuntimeError): reopened.ingest(self.path,"a","policy",2)
        self.assertEqual(reopened.search("return","a")[0]["version"],1)
        self.emb.fail=False
        reopened.ingest(self.path,"a","policy",2)
        self.assertIn("ten",reopened.search("return","a")[0]["text"])
        self.assertEqual(reopened.delete("a","policy",3),"deleted")
        self.assertEqual(reopened.search("return","a"),[])
        self.assertEqual(reopened.delete("a","policy",3),"skip")
        with self.assertRaises(Conflict): reopened.ingest(self.path,"a","policy",2)
        self.assertEqual(reopened.search("return","b")[0]["version"],1)
        with self.assertRaises(ValueError): KnowledgeStore(self.dsn,self.emb,"wrong",3,self.schema).initialize()
    def test_concurrent_same_source_same_version(self):
        def run():
            store=KnowledgeStore(self.dsn,FixtureEmbedding(),"fixture-v1",3,self.schema)
            return store.ingest(self.path,"a","policy",1)["status"]
        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertEqual(sorted(pool.map(lambda _:run(),range(2))),["skip","write"])
        self.assertEqual(len(self.store.search("return","a")),1)
