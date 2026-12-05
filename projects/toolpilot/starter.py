"""Build the read/write task tools first, before connecting a model."""
import sqlite3

def init_db(db):
    # TODO: create a table with id, title, done.
    raise NotImplementedError

def list_tasks(db):
    # TODO: use a real SQL query.
    raise NotImplementedError

def complete_task(db, task_id, *, role, approved):
    # TODO: check host role and approval, then parameterized UPDATE.
    # Repeating completion must not repeat an effect.
    raise NotImplementedError
