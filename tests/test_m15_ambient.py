"""Bounded local work, restart and concurrent duplicate prevention."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from projects.agent_ui.ambient import Jobs


class AmbientTests(unittest.TestCase):
    def test_deadline_order_single_tick_and_cancel(self):
        with TemporaryDirectory() as work:
            jobs = Jobs(Path(work)/"agent.sqlite")
            self.assertTrue(jobs.schedule("keep",5))
            self.assertFalse(jobs.schedule("keep",4))
            self.assertTrue(jobs.schedule("cancel",5))
            self.assertTrue(jobs.stop("cancel"))
            self.assertTrue(jobs.schedule("later",6))
            self.assertIsNone(jobs.tick(4))
            self.assertEqual(jobs.tick(6),"keep")
            self.assertEqual(jobs.tick(6),"later")
            self.assertIsNone(jobs.tick(6))
            self.assertFalse(jobs.stop("keep"))

    def test_no_duplicate_after_concurrent_tick_and_restart(self):
        with TemporaryDirectory() as work:
            path = Path(work)/"agent.sqlite"
            jobs = Jobs(path)
            jobs.schedule("event",10)
            with ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(jobs.tick,[10,10]))
            self.assertCountEqual(results,["event",None])
            rebuilt = Jobs(path)
            self.assertEqual(len(rebuilt.list_inbox()),1)
            self.assertIsNone(rebuilt.tick(100))
