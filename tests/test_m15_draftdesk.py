"""Draft corrections, restorations and feedback without external effects."""
import unittest

from projects.agent_ui.draftdesk import DraftDesk, VersionConflict


class DraftDeskTests(unittest.TestCase):
    def test_edit_restore_is_a_new_revision(self):
        desk = DraftDesk()
        first = desk.propose("returns", 0)
        edit = desk.edit("Confirm eligibility before replying.", first.number)
        restore = desk.restore(first.number, edit.number)
        self.assertEqual((restore.text, restore.event, restore.number), (first.text, "restore", 3))
        self.assertEqual(desk.history[2], edit)

    def test_stale_edit_and_missing_source_leave_draft_unchanged(self):
        desk = DraftDesk()
        first = desk.propose("hours", 0)
        with self.assertRaises(VersionConflict):
            desk.edit("A stale correction", 0)
        with self.assertRaises(KeyError):
            desk.propose("unknown", first.number)
        self.assertEqual(desk.current, first)
        self.assertEqual(len(desk.history), 2)

    def test_feedback_tied_to_revision(self):
        desk = DraftDesk()
        first = desk.propose("hours", 0)
        desk.record_feedback("needs_correction", first.number)
        corrected = desk.edit("These are example hours only.", first.number)
        with self.assertRaises(VersionConflict):
            desk.record_feedback("helpful", first.number)
        desk.record_feedback("helpful", corrected.number)
        self.assertEqual(desk.feedback, ((1, "needs_correction"), (2, "helpful")))
