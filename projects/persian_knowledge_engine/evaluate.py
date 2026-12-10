"""Run labeled retrieval evaluation against the actual persistent store."""
import argparse
import json
import os
from pathlib import Path
from statistics import mean
from time import perf_counter
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from .store import KnowledgeStore
from .core import evaluate

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--tenant",required=True)
    p.add_argument("--schema",default="m06_knowledge")
    p.add_argument("--split",choices=["dev","test"],required=True)
    p.add_argument("--mode",choices=["sparse","dense","hybrid","all"],default="all")
    args=p.parse_args()
    load_dotenv()
    model=os.getenv("M06_EMBEDDING_MODEL","text-embedding-3-small")
    emb=OpenAIEmbeddings(model=model,api_key=os.environ["AVALAI_API_KEY"],base_url="https://api.avalai.ir/v1",max_retries=0,request_timeout=30,check_embedding_ctx_length=False)
    store=KnowledgeStore(os.environ["M06_PG_DSN"],emb,"avalai:"+model,int(os.getenv("M06_EMBEDDING_DIM","1536")),args.schema)
    rows=json.loads((Path(__file__).parent/"data/qrels.json").read_text(encoding="utf-8"))
    report=[]
    for mode in (["sparse","dense","hybrid"] if args.mode=="all" else [args.mode]):
        for row in rows:
            if row["split"]!=args.split: continue
            start=perf_counter()
            results=store.search(row["query"],args.tenant,k=10,mode=mode)
            elapsed=(perf_counter()-start)*1000
            ranked=list(dict.fromkeys(x["source"] for x in results))
            report.append({"id":row["id"],"language":row["language"],"mode":mode,
                "ranked_sources":ranked,"latency_ms":elapsed,**evaluate(ranked,set(row["relevant"]),3)})
    aggregates={}
    for mode in sorted(set(r["mode"] for r in report)):
        for lang in ("all","fa","en"):
            group=[r for r in report if r["mode"]==mode and (lang=="all" or r["language"]==lang)]
            if group:
                aggregates[mode+"/"+lang]={"count":len(group),**{m:mean(r[m] for r in group) for m in ("precision","recall","mrr","latency_ms")}}
    print(json.dumps({"split":args.split,"k_sources":3,"candidate_chunks":10,"model":model,"summary":aggregates,"queries":report},ensure_ascii=False,indent=2))

if __name__=="__main__": main()
