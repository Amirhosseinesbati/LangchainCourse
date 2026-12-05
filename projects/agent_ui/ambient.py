"""One bounded local job per tick; no connecting, posting or notification sending."""
from contextlib import closing
from pathlib import Path
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
 id TEXT PRIMARY KEY, due INTEGER NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('pending','stopped','done'))
);
CREATE TABLE IF NOT EXISTS inbox (
 id TEXT PRIMARY KEY, note TEXT NOT NULL
);
"""


class Jobs:
    def __init__(self, path: str | Path):
        self.path = path
        with closing(sqlite3.connect(path)) as db:
            db.executescript(SCHEMA)

    def schedule(self, event_id: str, due: int) -> bool:
        if not event_id.strip() or type(due) is not int:
            raise ValueError("A stable event ID and integer due time are required")
        with closing(sqlite3.connect(self.path)) as db, db:
            row = db.execute(
                "INSERT INTO jobs VALUES (?,?,'pending') ON CONFLICT(id) DO NOTHING",
                (event_id,due),
            )
            return row.rowcount == 1

    def stop(self, event_id: str) -> bool:
        with closing(sqlite3.connect(self.path)) as db, db:
            row = db.execute("UPDATE jobs SET state='stopped' WHERE id=? AND state='pending'",
                             (event_id,))
            return row.rowcount == 1

    def tick(self, now: int) -> str | None:
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT id FROM jobs WHERE state='pending' AND due<=?"
                             " ORDER BY due,id LIMIT 1", (now,)).fetchone()
            if row is None:
                return None
            event_id = row[0]
            db.execute("INSERT INTO inbox VALUES (?,?)", (event_id,"A draft review is due."))
            db.execute("UPDATE jobs SET state='done' WHERE id=?", (event_id,))
            return event_id

    def list_inbox(self) -> list[tuple[str,str]]:
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT id,note FROM inbox ORDER BY id").fetchall()
