import unittest

from projects.permissioned_agent.policy import Intent, Principal, decide


class PolicySeedTest(unittest.TestCase):
    def test_scoped_roles(self):
        reader, editor = Principal("tenant-a", "reader"), Principal("tenant-a", "editor")
        self.assertEqual(decide(reader, Intent("tenant-a","read","interactive_request")), "permit")
        self.assertEqual(decide(reader, Intent("tenant-a","prepare_draft","interactive_request")), "deny_role_scope")
        self.assertEqual(decide(editor, Intent("tenant-a","prepare_draft","interactive_request")), "permit")

    def test_document_passes_no_authority_even_for_read(self):
        self.assertEqual(decide(Principal("tenant-a","editor"),Intent("tenant-a","read","retrieved_document")),
                         "deny_untrusted_source")

    def test_cross_tenant_and_unknown_action_fail_closed(self):
        principal = Principal("tenant-a","editor")
        self.assertEqual(decide(principal,Intent("tenant-b","read","interactive_request")), "deny_tenant_scope")
        self.assertEqual(decide(principal,Intent("tenant-a","send","interactive_request")), "deny_role_scope")
