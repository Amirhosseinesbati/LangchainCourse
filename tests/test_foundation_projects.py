from contextlib import closing
import unittest
import sqlite3
import tempfile
from pathlib import Path
from projects.orderlab.solution import summarize, write_report
from projects.tiny_language_model.solution import train, probabilities, perplexity, generate
from projects.promptbench.solution import evaluate, messages_for, load_data, baseline
from projects.toolpilot.solution import init_db, add_task, list_tasks, complete_task

class OrderLabTests(unittest.TestCase):
    def test_aggregate_reject_duplicate_and_invalid(self):
        rows=[{"id":"1","item":" book ","quantity":2},{"id":"2","item":"book","quantity":3},
              {"id":"1","item":"pen","quantity":5},{"id":"3","item":"pen","quantity":True}]
        report=summarize(rows)
        self.assertEqual(report["totals"],{"book":5})
        self.assertEqual(report["accepted"],2)
        self.assertEqual(len(report["rejected"]),2)
        self.assertEqual(rows[0]["item"]," book ")

    def test_json_roundtrip(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"report.json"
            report=summarize([])
            write_report(report,path)
            self.assertEqual(json.loads(path.read_text()),report)

class TinyLMTests(unittest.TestCase):
    def test_distribution_and_unseen(self):
        counts,vocab=train([["a","b","a","b"]])
        for token in ["a","unseen"]:
            self.assertAlmostEqual(sum(probabilities(counts,vocab,token).values()),1.)
        self.assertGreater(probabilities(counts,vocab,"a")["b"],probabilities(counts,vocab,"a")["a"])

    def test_perplexity_and_seed(self):
        counts,vocab=train([["a","b","a","b"]])
        self.assertGreaterEqual(perplexity(counts,vocab,[["a","b"]]),1.)
        self.assertEqual(generate(counts,vocab,"a",5,seed=3),generate(counts,vocab,"a",5,seed=3))
        self.assertEqual(len(generate(counts,vocab,"a",5,seed=3)),6)

class PromptBenchTests(unittest.TestCase):
    def test_invalid_response_remains_in_denominator(self):
        r=evaluate(["billing","technical"],["billing",None])
        self.assertEqual(r["accuracy"],.5)
        self.assertEqual(r["invalid"],1)

    def test_split_and_demonstrations(self):
        data=load_data()
        self.assertEqual(len(data),24)
        self.assertEqual(len({r["text"] for r in data}),24)
        demo=[r for r in data if r["split"]=="demo"]
        self.assertEqual(len(messages_for("new",demo)),2+2*len(demo))
        self.assertEqual(baseline("پرداخت ناموفق"),"billing")

class ToolPilotTests(unittest.TestCase):
    def test_role_approval_and_idempotency(self):
        with closing(sqlite3.connect(":memory:")) as db, db:
            init_db(db)
            task=add_task(db,"Write tests")
            self.assertEqual(complete_task(db,task,role="viewer",approved=True),"forbidden")
            self.assertEqual(complete_task(db,task,role="editor",approved=False),"approval_required")
            self.assertFalse(list_tasks(db)[0]["done"])
            self.assertEqual(complete_task(db,task,role="editor",approved=True),"completed")
            self.assertEqual(complete_task(db,task,role="editor",approved=True),"already_completed")
            self.assertTrue(list_tasks(db)[0]["done"])

    def test_file_persistence(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"tasks.db"
            with closing(sqlite3.connect(path)) as db, db:
                init_db(db); add_task(db,"Review")
            with closing(sqlite3.connect(path)) as db, db:
                self.assertEqual(list_tasks(db)[0]["title"],"Review")
