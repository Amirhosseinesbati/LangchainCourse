"""Defensive local approval exercise. The only effect is a synthetic draft row."""
from dataclasses import dataclass
import argparse
import hashlib
import json
import sqlite3

from .policy import Intent, Principal, decide


@dataclass(frozen=True)
class Draft:
    tenant: str
    document: str
    template: str


def digest(draft):
    canonical = json.dumps([draft.tenant, draft.document, draft.template],
                           ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def create_store():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE approval (
            id TEXT PRIMARY KEY, digest TEXT NOT NULL, expires_tick INTEGER NOT NULL,
            used INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE draft (
            tenant TEXT NOT NULL, document TEXT NOT NULL, template TEXT NOT NULL,
            PRIMARY KEY(tenant, document)
        );
        CREATE TABLE audit (
            tick INTEGER NOT NULL, decision TEXT NOT NULL
        );
    """)
    return db


def issue_fixture_approval(db, approval_id, draft, *, expires_tick):
    """Fixture issuer called only by a separate trusted reviewer in the lab."""
    with db:
        db.execute("INSERT INTO approval(id,digest,expires_tick) VALUES (?,?,?)",
                   (approval_id, digest(draft), expires_tick))


def submit(db, principal, *, intent, draft, approval_id, now):
    """A trusted caller constructs principal, intent source and the current tick."""
    decision = decide(principal, intent)
    if decision == "permit" and (intent.operation != "prepare_draft"
                                  or intent.tenant != draft.tenant):
        decision = "deny_intent_binding"
    if decision == "permit" and draft.template not in {"followup", "summary"}:
        decision = "deny_template"
    with db:
        if decision == "permit":
            matched = db.execute(
                "UPDATE approval SET used = 1 "
                "WHERE id = ? AND digest = ? AND expires_tick > ? AND used = 0",
                (approval_id, digest(draft), now)).rowcount
            if matched != 1:
                decision = "deny_approval"
            else:
                db.execute("INSERT INTO draft VALUES (?,?,?) "
                           "ON CONFLICT(tenant,document) DO UPDATE SET template=excluded.template",
                           (draft.tenant, draft.document, draft.template))
                decision = "draft_saved"
        db.execute("INSERT INTO audit VALUES (?,?)", (now, decision))
    return decision


def purge_audit(db, *, before_tick):
    with db:
        return db.execute("DELETE FROM audit WHERE tick < ?", (before_tick,)).rowcount


def demo():
    from contextlib import closing

    with closing(create_store()) as db:
        principal = Principal("fixture-tenant", "editor")
        request = Intent("fixture-tenant", "prepare_draft", "interactive_request")
        draft = Draft("fixture-tenant", "fixture-record", "summary")
        issue_fixture_approval(db, "fixture-approval", draft, expires_tick=8)
        return [submit(db, principal, intent=request, draft=draft,
                       approval_id="fixture-approval", now=now) for now in (2, 3)]


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    print(json.dumps(demo()))
