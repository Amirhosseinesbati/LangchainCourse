"""Optional SQLite restart lab. No external actions are performed."""
from contextlib import contextmanager
import sqlite3

from .workflow import build_workflow


class SQLiteLedger:
    def __init__(self, path):
        self.path = path
        with sqlite3.connect(path) as con:
            con.execute("CREATE TABLE IF NOT EXISTS completed(request_id TEXT PRIMARY KEY)")
    def add(self, request_id):
        with sqlite3.connect(self.path) as con:
            con.execute("INSERT INTO completed VALUES (?) ON CONFLICT DO NOTHING", (request_id,))
    def completed(self):
        with sqlite3.connect(self.path) as con:
            return {row[0] for row in con.execute("SELECT request_id FROM completed")}


@contextmanager
def open_workflow(checkpoints, ledger_path):
    from langgraph.checkpoint.sqlite import SqliteSaver
    ledger=SQLiteLedger(ledger_path)
    with SqliteSaver.from_conn_string(str(checkpoints)) as saver:
        yield build_workflow(checkpointer=saver, ledger=ledger), ledger
