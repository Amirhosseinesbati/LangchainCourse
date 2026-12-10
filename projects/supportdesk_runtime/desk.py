"""Write-side boundary for an agent-assisted support desk (local SQLite)."""
from contextlib import contextmanager, closing
from dataclasses import dataclass
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS proposals (
    shop TEXT NOT NULL, request_id TEXT NOT NULL, ticket TEXT NOT NULL,
    note TEXT NOT NULL, state TEXT NOT NULL CHECK(state IN ('pending','rejected','applied')),
    PRIMARY KEY (shop, request_id)
);
CREATE TABLE IF NOT EXISTS notes (
    shop TEXT NOT NULL, request_id TEXT NOT NULL, ticket TEXT NOT NULL,
    note TEXT NOT NULL, PRIMARY KEY (shop, request_id)
);
"""

@dataclass(frozen=True)
class Actor:
    """Supply from authenticated application context, not a model argument."""
    shop: str
    reviewer: bool = False

class Conflict(Exception):
    pass

class Desk:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db:
            db.executescript(SCHEMA)

    @contextmanager
    def _transaction(self):
        with closing(sqlite3.connect(self.path, isolation_level=None)) as db:
            db.execute("BEGIN IMMEDIATE")
            try:
                yield db
            except BaseException:
                db.rollback()
                raise
            else:
                db.commit()

    def propose(self, actor, request_id, ticket, note):
        if not request_id.strip() or not ticket.strip() or not note.strip() or len(note) > 400:
            raise ValueError("Invalid proposal")
        key = (actor.shop, request_id)
        with self._transaction() as db:
            current = db.execute(
                "SELECT ticket,note,state FROM proposals WHERE shop=? AND request_id=?", key
            ).fetchone()
            if current is None:
                db.execute("INSERT INTO proposals VALUES (?,?,?,?,'pending')", (*key, ticket, note))
                return "pending"
            if current[:2] != (ticket, note):
                raise Conflict("The request id is already bound to another proposal")
            return current[2]

    def review(self, actor, request_id, *, approve: bool):
        if not actor.reviewer:
            raise PermissionError("Reviewer required")
        if type(approve) is not bool:
            raise ValueError("A boolean decision is required")
        key = (actor.shop, request_id)
        final = "applied" if approve else "rejected"
        with self._transaction() as db:
            proposal = db.execute(
                "SELECT ticket,note,state FROM proposals WHERE shop=? AND request_id=?", key
            ).fetchone()
            if proposal is None:
                raise KeyError("Proposal not found in this shop")
            ticket, note, state = proposal
            if state == final:
                return state
            if state != "pending":
                raise Conflict("A final decision cannot be changed")
            if approve:
                db.execute("INSERT INTO notes VALUES (?,?,?,?)", (*key, ticket, note))
            db.execute("UPDATE proposals SET state=? WHERE shop=? AND request_id=?", (final, *key))
            return final

    def notes(self, actor):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute(
                "SELECT ticket,note FROM notes WHERE shop=? ORDER BY request_id", (actor.shop,)
            ).fetchall()
