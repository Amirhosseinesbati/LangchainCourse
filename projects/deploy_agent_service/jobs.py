"""Persist a bounded local queue and one fixture effect per job."""
from contextlib import closing
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS job (
    id INTEGER PRIMARY KEY,
    tenant TEXT NOT NULL,
    request_key TEXT NOT NULL,
    template TEXT NOT NULL,
    state TEXT NOT NULL CHECK(state IN ('queued','done','failed')),
    attempts INTEGER NOT NULL DEFAULT 0,
    UNIQUE(tenant, request_key)
);
CREATE TABLE IF NOT EXISTS result (
    job_id INTEGER PRIMARY KEY,
    value TEXT NOT NULL,
    FOREIGN KEY(job_id) REFERENCES job(id)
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


def lookup(path, *, tenant, job_id):
    with closing(sqlite3.connect(path)) as db:
        return db.execute(
            "SELECT j.state, j.attempts, r.value FROM job AS j LEFT JOIN result AS r "
            "ON r.job_id = j.id WHERE j.tenant = ? AND j.id = ?", (tenant, job_id)
        ).fetchone()


def process_once(path, *, max_attempts=3, simulate_retry=False):
    """Single bounded local tick. No external I/O occurs while holding the write lock."""
    if type(max_attempts) is not int or max_attempts < 1:
        raise ValueError("max_attempts")
    with closing(sqlite3.connect(path)) as db:
        with db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT id,template,attempts FROM job WHERE state='queued' "
                             "ORDER BY attempts,id LIMIT 1").fetchone()
            if row is None:
                return None
            job_id, template, attempts = row
            if simulate_retry:
                status = "failed" if attempts+1 >= max_attempts else "queued"
            else:
                db.execute("INSERT INTO result(job_id,value) VALUES (?,?)",
                           (job_id, f"fixture:{template}"))
                status = "done"
            db.execute("UPDATE job SET state=?,attempts=? WHERE id=?",
                       (status, attempts+1, job_id))
            return job_id, status


def backup(path, destination):
    from pathlib import Path

    path, destination = Path(path), Path(destination)
    if not path.is_file() or path.resolve() == destination.resolve():
        raise ValueError("existing source and distinct backup destination required")
    with destination.open("xb"):
        pass  # do not silently replace an existing backup
    try:
        with closing(sqlite3.connect(path)) as source, closing(sqlite3.connect(destination)) as target:
            source.backup(target)
            if target.execute("PRAGMA integrity_check").fetchone() != ("ok",):
                raise ValueError("backup integrity check failed")
    except Exception:
        destination.unlink()
        raise
