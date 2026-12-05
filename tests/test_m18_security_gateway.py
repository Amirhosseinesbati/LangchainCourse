import sqlite3
import unittest

from projects.permissioned_agent.gateway import (
    Draft, create_store, demo, issue_fixture_approval, purge_audit, submit,
)
from projects.permissioned_agent.policy import Intent, Principal


class SecurityGatewayTest(unittest.TestCase):
    def setUp(self):
        self.db = create_store()
        self.addCleanup(self.db.close)
        self.draft = Draft("a", "fixture-private-record", "summary")
        self.request = Intent("a", "prepare_draft", "interactive_request")
        self.principal = Principal("a", "editor")

    def send(self, *, draft=None, intent=None, now=2):
        return submit(self.db, self.principal, intent=intent or self.request,
                      draft=draft or self.draft, approval_id="approval", now=now)

    def test_denies_missing_expired_and_reused_approval(self):
        self.assertEqual(self.send(), "deny_approval")
        issue_fixture_approval(self.db, "approval", self.draft, expires_tick=4)
        self.assertEqual(self.send(now=4), "deny_approval")
        self.assertEqual(self.send(now=3), "draft_saved")
        self.assertEqual(self.send(now=3), "deny_approval")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM draft").fetchone(), (1,))

    def test_payload_and_tenant_binding(self):
        issue_fixture_approval(self.db, "approval", self.draft, expires_tick=9)
        self.assertEqual(self.send(draft=Draft("a", "other", "summary")), "deny_approval")
        self.assertEqual(self.send(draft=Draft("b", "other", "summary")), "deny_intent_binding")
        self.assertEqual(self.send(), "draft_saved")

    def test_acquires_no_document_authority(self):
        issue_fixture_approval(self.db, "approval", self.draft, expires_tick=9)
        intent = Intent("a","prepare_draft","retrieved_document")
        self.assertEqual(self.send(intent=intent), "deny_untrusted_source")
        self.assertEqual(self.db.execute("SELECT used FROM approval").fetchone(), (0,))

    def test_audit_minimization_and_retention(self):
        self.send(now=1)
        self.send(now=2)
        self.assertEqual(purge_audit(self.db,before_tick=2), 1)
        self.assertEqual(self.db.execute("SELECT * FROM audit").fetchall(), [(2,"deny_approval")])

    def test_approval_and_effect_rollback_together(self):
        issue_fixture_approval(self.db, "approval", self.draft, expires_tick=9)
        self.db.execute("DROP TABLE draft")
        with self.assertRaises(sqlite3.OperationalError):
            self.send()
        self.assertEqual(self.db.execute("SELECT used FROM approval").fetchone(), (0,))

    def test_demo(self):
        self.assertEqual(demo(), ["draft_saved","deny_approval"])
