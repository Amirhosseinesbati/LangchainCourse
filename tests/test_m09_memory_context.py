"""M09 independent labs and durable, scoped preference behavior."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from projects.memory_mate.store import PreferenceStore,Scope
from projects.memory_mate.__main__ import run_demo

ROOT=Path(__file__).resolve().parents[1]


class MemoryContextTests(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name)/"memory.db"
        self.store=PreferenceStore(self.path)
        self.a=Scope("premium","sam")
        self.b=Scope("trial","sam")

    def record(self, scope,key,value,expected=0,confirmed=True):
        return self.store.remember(scope,key,value,expected=expected,
                                   confirmed=confirmed,source="turn-test")

    def test_scoped_update_and_budget(self):
        self.record(self.a,"language","fa")
        self.record(self.b,"language","ar")
        self.record(self.a,"tone","friendly")
        with self.assertRaises(PermissionError):
            self.record(self.a,"language","en",1,False)
        self.assertEqual(self.store.context(self.a,["language","tone"],17),{"language":"fa"})
        self.assertEqual(self.store.context(self.b,["language"],40),{"language":"ar"})
        self.assertEqual(self.store.context(Scope("premium","not-sam"),["language"],40),{})

    def test_correction_forget_and_stale_writer(self):
        self.record(self.a,"tone","formal")
        self.record(self.a,"tone","friendly",1)
        self.record(self.b,"tone","formal")
        self.assertEqual(PreferenceStore(self.path).get(self.a,"tone").value,"friendly")
        self.store.forget(self.a,"tone",expected=2)
        with closing(sqlite3.connect(self.path)) as db:
            rows=db.execute("SELECT tenant,value FROM history").fetchall()
        self.assertEqual(rows,[("trial","formal")])
        self.assertIsNone(self.store.get(self.a,"tone"))
        with self.assertRaises(ValueError):
            self.record(self.a,"tone","formal",2)
        self.assertEqual(self.record(self.a,"tone","formal",3).revision,4)

    def test_demo_labelled_fixture(self):
        result=run_demo(Path(self.path.parent)/"demo.db")
        self.assertEqual(result["correct"],result["total"])
        self.assertEqual(result["baseline_correct"],2)
        self.assertEqual(result["forgotten"]["context"],{})

    def test_seven_independent_labs(self):
        for i in range(1,8):
            with self.subTest(unit=i):
                lessons=list((ROOT/"modules/M09-memory-context").glob(f"M09.{i:02d}-*"))
                self.assertEqual(len(lessons),1)
                for file in ("notes.fa.md","references.md","lesson-plan.md","teacher-guide.md",
                             "exercises.md","solutions.md","slides/lecture.json","notebooks/lab.ipynb"):
                    self.assertTrue((lessons[0]/file).is_file())
                nb=json.loads((lessons[0]/"notebooks/lab.ipynb").read_text(encoding="utf-8"))
                source="\n\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code")
                with TemporaryDirectory() as work:
                    proc=subprocess.run([sys.executable,"-I","-X","utf8","-c",source+"\nassert offline_checks_passed\n"],
                                        cwd=work,capture_output=True,encoding="utf-8",timeout=30)
                self.assertEqual(proc.returncode,0,proc.stderr)
