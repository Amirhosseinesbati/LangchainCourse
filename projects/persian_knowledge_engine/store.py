"""Persistent PostgreSQL reference implementation. Single model per schema.
An application must authenticate tenant and ACL before calling this trusted library.
"""
from .core import change_action, chunk_sections, digest, parse_file, rank_bm25, rrf, validate_vector
import numpy as np
import psycopg
from pgvector.psycopg import register_vector
from psycopg import sql

class KnowledgeStore:
    def __init__(self,dsn,embedding,model,dimension,schema="m06_knowledge"):
        if not 1<=dimension<=16000 or not model:
            raise ValueError("invalid embedding configuration")
        self.dsn,self.embedding,self.model,self.dimension,self.schema=dsn,embedding,model,dimension,schema
        self.sources=sql.Identifier(schema,"sources")
        self.chunks=sql.Identifier(schema,"chunks")
        self.config=sql.Identifier(schema,"config")

    def initialize(self):
        with psycopg.connect(self.dsn) as conn:
            conn.execute("SELECT pg_advisory_xact_lock(hashtextextended(%s,0))",(self.schema,))
            conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
            conn.execute(sql.SQL("CREATE SCHEMA IF NOT EXISTS {}").format(sql.Identifier(self.schema)))
            conn.execute(sql.SQL("""CREATE TABLE IF NOT EXISTS {} (
                singleton boolean PRIMARY KEY CHECK(singleton), model text NOT NULL,
                dimension integer NOT NULL)""").format(self.config))
            conn.execute(sql.SQL("INSERT INTO {} VALUES (true,%s,%s) ON CONFLICT DO NOTHING").format(self.config),(self.model,self.dimension))
            self._check(conn)
            conn.execute(sql.SQL("""CREATE TABLE IF NOT EXISTS {} (
                tenant text NOT NULL, source text NOT NULL, version bigint NOT NULL CHECK(version>0),
                fingerprint text NOT NULL, deleted boolean NOT NULL, acl text NOT NULL CHECK(acl IN ('public','internal')),
                PRIMARY KEY(tenant,source))""").format(self.sources))
            conn.execute(sql.SQL("""CREATE TABLE IF NOT EXISTS {} (
                id text PRIMARY KEY, tenant text NOT NULL, source text NOT NULL, locator text NOT NULL,
                start_index integer NOT NULL, body text NOT NULL, embedding vector({}),
                FOREIGN KEY(tenant,source) REFERENCES {}(tenant,source) ON DELETE CASCADE)""")
                .format(self.chunks,sql.Literal(self.dimension),self.sources))
            conn.execute(sql.SQL("CREATE INDEX IF NOT EXISTS chunks_scope ON {}(tenant,source)").format(self.chunks))

    def _check(self,conn):
        row=conn.execute(sql.SQL("SELECT model,dimension FROM {} WHERE singleton").format(self.config)).fetchone()
        if row!=(self.model,self.dimension):
            raise ValueError("embedding model/dimension mismatch; migrate to a new schema")

    def _lock(self,conn,tenant,source):
        conn.execute("SELECT pg_advisory_xact_lock(hashtextextended(%s,0))",(digest([self.schema,tenant,source]),))
        return conn.execute(sql.SQL("SELECT version,fingerprint,deleted FROM {} WHERE tenant=%s AND source=%s").format(self.sources),(tenant,source)).fetchone()

    @staticmethod
    def _scope(tenant,source,acl):
        if not tenant or not source or acl not in {"public","internal"}:
            raise ValueError("invalid scope")

    def ingest(self,path,tenant,source,version,acl="public",size=600,overlap=80):
        self._scope(tenant,source,acl)
        sections=parse_file(path)
        chunks=chunk_sections(sections,tenant,source,size,overlap)
        fingerprint=digest([[(s.locator,s.text) for s in sections],acl,self.model,self.dimension,size,overlap,"fixed-v1"])
        with psycopg.connect(self.dsn) as conn:
            register_vector(conn)
            self._check(conn)
            old=self._lock(conn,tenant,source)
            if change_action(old,version,fingerprint,False)=="skip":
                return {"status":"skip","chunks":len(chunks)}
            # Educational single-source serialized writer: external latency holds the lock.
            # A production outbox/staging design should prepare outside the write transaction.
            vectors=self.embedding.embed_documents([c.text for c in chunks])
            if len(vectors)!=len(chunks):
                raise ValueError("embedding count mismatch")
            vectors=[np.asarray(validate_vector(v,self.dimension),dtype=np.float32) for v in vectors]
            conn.execute(sql.SQL("""INSERT INTO {} VALUES (%s,%s,%s,%s,false,%s)
                ON CONFLICT(tenant,source) DO UPDATE SET version=EXCLUDED.version,
                fingerprint=EXCLUDED.fingerprint,deleted=false,acl=EXCLUDED.acl""").format(self.sources),
                (tenant,source,version,fingerprint,acl))
            conn.execute(sql.SQL("DELETE FROM {} WHERE tenant=%s AND source=%s").format(self.chunks),(tenant,source))
            with conn.cursor() as cur:
                cur.executemany(sql.SQL("INSERT INTO {} VALUES (%s,%s,%s,%s,%s,%s,%s)").format(self.chunks),
                    [(c.id,tenant,source,c.locator,c.start,c.text,v) for c,v in zip(chunks,vectors)])
            return {"status":"write","chunks":len(chunks)}

    def delete(self,tenant,source,version):
        self._scope(tenant,source,"public")
        with psycopg.connect(self.dsn) as conn:
            self._check(conn)
            old=self._lock(conn,tenant,source)
            if change_action(old,version,"deleted",True)=="skip":
                return "skip"
            conn.execute(sql.SQL("""INSERT INTO {} VALUES (%s,%s,%s,'deleted',true,'internal')
                ON CONFLICT(tenant,source) DO UPDATE SET version=EXCLUDED.version,
                fingerprint='deleted',deleted=true,acl='internal'""").format(self.sources),(tenant,source,version))
            conn.execute(sql.SQL("DELETE FROM {} WHERE tenant=%s AND source=%s").format(self.chunks),(tenant,source))
            return "deleted"

    def search(self,query,tenant,internal=False,k=5,mode="hybrid"):
        if not tenant or not query.strip() or not 1<=k<=100 or mode not in {"sparse","dense","hybrid"}:
            raise ValueError("invalid query, scope, k or mode")
        vector=None
        if mode!="sparse":
            vector=np.asarray(validate_vector(self.embedding.embed_query(query),self.dimension),dtype=np.float32)
        # One repeatable read snapshot for sparse, dense and final evidence.
        with psycopg.connect(self.dsn) as conn:
            conn.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
            register_vector(conn)
            self._check(conn)
            scope=sql.SQL(""" FROM {} c JOIN {} s USING(tenant,source)
                WHERE c.tenant=%s AND NOT s.deleted AND (s.acl='public' OR %s)""").format(self.chunks,self.sources)
            rows=conn.execute(sql.SQL("SELECT c.id,c.body,c.source,c.locator,c.start_index,s.version")+scope,(tenant,internal)).fetchall()
            by_id={r[0]:r for r in rows}
            sparse=rank_bm25(query,{r[0]:r[1] for r in rows},k*3) if mode!="dense" else []
            dense=[]
            if vector is not None:
                dense=[r[0] for r in conn.execute(sql.SQL("SELECT c.id")+scope+
                    sql.SQL(" ORDER BY c.embedding <=> %s,c.id LIMIT %s"),(tenant,internal,vector,k*3)).fetchall()]
            ranked=rrf([sparse,dense],k) if mode=="hybrid" else (sparse if mode=="sparse" else dense)[:k]
            return [{"id":key,"text":by_id[key][1],"source":by_id[key][2],"locator":by_id[key][3],
                     "start":by_id[key][4],"version":by_id[key][5]} for key in ranked]
