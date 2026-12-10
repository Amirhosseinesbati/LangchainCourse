from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from projects.deploy_agent_service.jobs import backup, enqueue, initialize, lookup, process_once


class DeploymentRuntimeTest(unittest.TestCase):
    def setUp(self):
        d = TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        self.db = self.root/"jobs.db"
        initialize(self.db)

    def put(self, key="a"):
        return enqueue(self.db,tenant="a",request_key=key,template="summary",capacity=4)[1]

    def test_worker_has_only_one_durable_local_effect(self):
        job = self.put()
        self.assertEqual(process_once(self.db),(job,"done"))
        self.assertIsNone(process_once(self.db))
        self.assertEqual(lookup(self.db,tenant="a",job_id=job),("done",1,"fixture:summary"))
        self.assertIsNone(lookup(self.db,tenant="b",job_id=job))

    def test_retry_limit_and_fairer_order(self):
        first, second = self.put(), self.put("b")
        self.assertEqual(process_once(self.db,max_attempts=2,simulate_retry=True),(first,"queued"))
        self.assertEqual(process_once(self.db,max_attempts=2),(second,"done"))
        self.assertEqual(process_once(self.db,max_attempts=2,simulate_retry=True),(first,"failed"))
        self.assertIsNone(process_once(self.db))
        self.assertEqual(lookup(self.db,tenant="a",job_id=first),("failed",2,None))

    def test_backup_restore_isolated_and_not_overwritten(self):
        job = self.put()
        dest = self.root/"snapshot.db"
        backup(self.db,dest)
        with self.assertRaises(FileExistsError):
            backup(self.db,dest)
        self.assertEqual(process_once(self.db),(job,"done"))
        restored = self.root/"restored.db"
        backup(dest,restored)
        self.assertEqual(lookup(restored,tenant="a",job_id=job),("queued",0,None))
        self.assertEqual(process_once(restored),(job,"done"))
