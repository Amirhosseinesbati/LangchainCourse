"""Deployment lab seed: persistent idempotent enqueue and bounded queue."""
from contextlib import closing
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS job (
    id INTEGER PRIMARY KEY,
    tenant TEXT NOT NULL,
    request_key TEXT NOT NULL,
    template TEXT NOT NULL,
    state TEXT NOT NULL CHECK(state IN ('queued','done')),
    UNIQUE(tenant, request_key)
);
"""


def initialize(path):
    with closing(sqlite3.connect(path)) as db:
        with db:
            db.executescript(SCHEMA)


def enqueue(path, *, tenant, request_key, template, capacity):
    if (not tenant or not request_key or template not in {"summary","followup"}
            or type(capacity) is not int or capacity < 1):
        raise ValueError("invalid fixture request")
    with closing(sqlite3.connect(path)) as db:
        with db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT id,template FROM job WHERE tenant=? AND request_key=?",
                             (tenant,request_key)).fetchone()
            if row:
                return ("existing", row[0]) if row[1] == template else ("conflict", None)
            pending, = db.execute("SELECT COUNT(*) FROM job WHERE tenant=? AND state='queued'",
                                  (tenant,)).fetchone()
            if pending >= capacity:
                return ("full", None)
            job = db.execute("INSERT INTO job(tenant,request_key,template,state) VALUES (?,?,?,'queued')",
                             (tenant,request_key,template)).lastrowid
    return ("created",job)
