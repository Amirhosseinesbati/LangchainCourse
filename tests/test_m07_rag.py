"""M07 source and local behavior gates."""
import contextlib
import io
import json
from pathlib import Path
import unittest
from projects.persian_knowledge_engine.rag import pack, validate_answer, Answer, Claim, RAGEngine

ROOT=Path(__file__).resolve().parents[1]
def row(key,text,version=1):
    return {"id":key,"text":text,"source":key,"locator":"text","start":0,"version":version}

class RAGTests(unittest.TestCase):
    def test_all_nine_independent_labs(self):
        for i in range(1,10):
            with self.subTest(unit=i):
                dirs=list((ROOT/"modules/M07-rag-engineering").glob(f"M07.{i:02d}-*"))
                self.assertEqual(len(dirs),1)
                for name in ("notes.fa.md","references.md","lesson-plan.md","teacher-guide.md","exercises.md","solutions.md","slides/lecture.json","notebooks/lab.ipynb"):
                    self.assertTrue((dirs[0]/name).exists())
                nb=json.loads((dirs[0]/"notebooks/lab.ipynb").read_text(encoding="utf-8"))
                ns={}
                with contextlib.redirect_stdout(io.StringIO()):
                    for c in nb["cells"]:
                        if c["cell_type"]=="code" and "skip-execution" not in c.get("metadata",{}).get("tags",[]):
                            exec(compile("".join(c["source"]),c["id"],"exec"),ns)
                self.assertTrue(ns["offline_checks_passed"])
    def test_pack_budget_and_dedup(self):
        x=row("a","return in seven days")
        selected=pack([x,x,row("b","x"*100)],20)
        self.assertEqual([r["id"] for r in selected],["a"])
    def test_quote_must_be_in_cited_evidence(self):
        rows=[row("a","return in seven days")]
        good=Answer(claims=[Claim(text="seven days",source_id="a",quote="seven days")])
        self.assertEqual(validate_answer(good,rows),good)
        bad=Answer(claims=[Claim(text="ten days",source_id="a",quote="ten days")])
        self.assertTrue(validate_answer(bad,rows).abstained)
    def test_no_evidence_never_calls_generator(self):
        class Store:
            def search(self,*args,**kwargs): return []
        def generate(*args): raise AssertionError("generator must not run")
        self.assertTrue(RAGEngine(Store(),generate).ask("return","a").abstained)
    def test_retrieval_scope_and_unknown_citation(self):
        class Store:
            def search(self,q,tenant,internal,k,mode):
                assert tenant=="a" and internal is False
                return [row("a","return seven days")]
        def generate(q,rows): return Answer(claims=[Claim(text="secret",source_id="b",quote="secret")])
        self.assertTrue(RAGEngine(Store(),generate).ask("return","a").abstained)


    def test_exact_quote_does_not_authorize_false_paraphrase(self):
        class Store:
            def search(self,*args,**kwargs):
                return [row("policy","مهلت مرجوعی هفت روز است")]
        def generate(*args):
            return Answer(claims=[Claim(text="مهلت ده روز است",
                                       source_id="policy",quote="هفت روز")])
        answer=RAGEngine(Store(),generate).ask("مهلت چیست؟","shop")
        self.assertFalse(answer.abstained)
        self.assertEqual(answer.claims,[Claim(text="هفت روز",source_id="policy",quote="هفت روز")])

    def test_trace_resolves_citation_to_original_location(self):
        class Store:
            def search(self,*args): return [row("a","return in seven days",2)]
        def generate(q,rows):
            return Answer(claims=[Claim(text="seven days",source_id="a",quote="seven days")])
        result=RAGEngine(Store(),generate).ask_with_evidence("return","a")
        self.assertEqual(result.answer.claims[0].source_id,"a")
        self.assertEqual(result.citations[0].version,2)
        self.assertEqual(result.citations[0].locator,"text")
        self.assertEqual(result.citations[0].quote_start,10)
        self.assertEqual(result.citations[0].quote_end,20)

    def test_abstention_does_not_expose_unused_evidence(self):
        class Store:
            def search(self,*args): return [row("a","return in seven days")]
        def generate(q,rows): return Answer(abstained=True)
        result=RAGEngine(Store(),generate).ask_with_evidence("return","a")
        self.assertTrue(result.answer.abstained)
        self.assertEqual(result.citations,[])

    def test_project_notebook_offline_contract(self):
        nb=json.loads((ROOT/"modules/M07-rag-engineering/project/notebooks/lab.ipynb").read_text(encoding="utf-8"))
        ns={}
        with contextlib.redirect_stdout(io.StringIO()):
            for c in nb["cells"]:
                if c["cell_type"]=="code" and "skip-execution" not in c.get("metadata",{}).get("tags",[]):
                    exec(compile("".join(c["source"]),c["id"],"exec"),ns)
        self.assertTrue(ns["offline_checks_passed"])
