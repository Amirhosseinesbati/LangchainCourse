"""Teaching store: owner-confirmed data is separate from application policy."""
from contextlib import contextmanager, closing
from dataclasses import dataclass
import sqlite3

# Fixed, bounded values keep this preference store from becoming a prompt store.
ALLOWED = {
    "language": {"fa", "en", "ar"},
    "length": {"short", "detailed"},
    "tone": {"formal", "friendly"},
}


@dataclass(frozen=True)
class Scope:
    tenant: str
    user: str

    def __post_init__(self):
        if not self.tenant.strip() or not self.user.strip():
            raise ValueError("usable identities required")


@dataclass(frozen=True)
class Preference:
    value: str
    revision: int
    source: str


class PreferenceStore:
    """Trusted application caller binds authenticated Scope and confirms writes.

    A row ID from a model cannot grant access. No remote endpoint is exposed.
    Historical values live only until the preference is forgotten.
    """
    def __init__(self, path):
        self.path = path
        with self._connection() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS slot (
                    tenant TEXT, user TEXT, key TEXT, revision INTEGER, deleted INTEGER,
                    PRIMARY KEY(tenant,user,key)
                );
                CREATE TABLE IF NOT EXISTS history (
                    tenant TEXT, user TEXT, key TEXT, revision INTEGER, value TEXT, source TEXT,
                    PRIMARY KEY(tenant,user,key,revision)
                );
            """)

    @contextmanager
    def _connection(self, write=False):
        with closing(sqlite3.connect(self.path,timeout=5)) as db:
            with db:
                if write:
                    db.execute("BEGIN IMMEDIATE")
                yield db

    @staticmethod
    def _slot(scope,key):
        if key not in ALLOWED:
            raise ValueError("unknown preference")
        return scope.tenant,scope.user,key

    @staticmethod
    def _revision(db, args):
        value=db.execute("SELECT revision,deleted FROM slot WHERE tenant=? AND user=? AND key=?",args).fetchone()
        return value if value is not None else (0,False)

    def state(self, scope, key):
        """Return (last revision, is deleted), also usable after a forget."""
        with self._connection() as db:
            return self._revision(db,self._slot(scope,key))

    def remember(self, scope, key, value, *, expected, source, confirmed):
        if type(confirmed) is not bool or not confirmed:
            raise PermissionError("outside evidence does not authorize a write")
        args=self._slot(scope,key)
        if value not in ALLOWED[key] or not source.strip() or len(source)>128:
            raise ValueError("invalid value or source reference")
        with self._connection(write=True) as db:
            revision,_=self._revision(db,args)
            if revision != expected:
                raise ValueError("stale revision")
            rev=revision+1
            db.execute("INSERT INTO slot VALUES (?,?,?,?,0) ON CONFLICT(tenant,user,key) "
                       "DO UPDATE SET revision=excluded.revision,deleted=0",(*args,rev))
            db.execute("INSERT INTO history VALUES (?,?,?,?,?,?)",(*args,rev,value,source))
            return Preference(value,rev,source)

    def get(self, scope, key):
        args=self._slot(scope,key)
        with self._connection() as db:
            row=db.execute("""
                 SELECT history.value,history.revision,history.source
                 FROM history JOIN slot USING(tenant,user,key,revision)
                 WHERE history.tenant=? AND history.user=? AND history.key=? AND slot.deleted=0
                 """,args).fetchone()
            return Preference(*row) if row is not None else None

    def forget(self, scope, key, *, expected):
        args=self._slot(scope,key)
        with self._connection(write=True) as db:
            revision,deleted=self._revision(db,args)
            if revision != expected:
                raise ValueError("stale revision")
            if revision==0 or deleted:
                return revision
            db.execute("DELETE FROM history WHERE tenant=? AND user=? AND key=?",args)
            db.execute("UPDATE slot SET deleted=1,revision=? WHERE tenant=? AND user=? AND key=?",
                       (revision+1,*args))
            return revision+1

    def context(self, scope, keys, max_characters):
        """Return only requested, scoped records; budget compact JSON characters."""
        if max_characters<2:
            raise ValueError("JSON object needs at least two characters")
        import json
        result={}
        for key in dict.fromkeys(keys):
            pref=self.get(scope,key)
            if pref is None:
                continue
            candidate={**result,key:pref.value}
            if len(json.dumps(candidate,ensure_ascii=False,separators=(",",":")))<=max_characters:
                result=candidate
        return result
