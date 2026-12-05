from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from projects.deploy_agent_service.jobs import enqueue, initialize


class QueueSeedTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.db = Path(directory.name) / "job.sqlite"
        initialize(self.db)

    def put(self, key="a", template="summary", tenant="fixture", capacity=1):
        return enqueue(self.db,tenant=tenant,request_key=key,
                       template=template,capacity=capacity)

    def test_same_key_reopens_same_job_and_rejects_different_intent(self):
        status, job = self.put()
        self.assertEqual(status,"created")
        initialize(self.db)
        self.assertEqual(self.put(),("existing",job))
        self.assertEqual(self.put(template="followup"),("conflict",None))

    def test_capacity_is_tenant_scoped(self):
        self.put()
        self.assertEqual(self.put(key="b"),("full",None))
        self.assertEqual(self.put(tenant="other")[0],"created")

    def test_concurrent_replay_creates_one_row(self):
        with ThreadPoolExecutor(max_workers=2) as pool:
            result = list(pool.map(lambda _: self.put(), range(2)))
        self.assertEqual(sorted(status for status,_ in result),["created","existing"])
        self.assertEqual(result[0][1],result[1][1])
