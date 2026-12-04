"""Trusted local CLI; never expose tenant flags as authentication."""
import argparse
import json
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from .store import KnowledgeStore

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema",default="m06_knowledge")
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("init")
    for command in ("ingest","delete"):
        p=sub.add_parser(command)
        p.add_argument("--tenant",required=True)
        p.add_argument("--source",required=True)
        p.add_argument("--version",required=True,type=int)
        if command=="ingest":
            p.add_argument("path")
            p.add_argument("--acl",choices=["public","internal"],default="public")
    p=sub.add_parser("search")
    p.add_argument("query")
    p.add_argument("--tenant",required=True)
    p.add_argument("--internal",action="store_true")
    p.add_argument("--mode",choices=["sparse","dense","hybrid"],default="hybrid")
    p.add_argument("--k",type=int,default=5)
    args=parser.parse_args()
    load_dotenv()
    model=os.environ.get("M06_EMBEDDING_MODEL","text-embedding-3-small")
    dim=int(os.environ.get("M06_EMBEDDING_DIM","1536"))
    embedding=OpenAIEmbeddings(model=model,api_key=os.environ["AVALAI_API_KEY"],
        base_url="https://api.avalai.ir/v1",max_retries=0,request_timeout=30,check_embedding_ctx_length=False)
    store=KnowledgeStore(os.environ["M06_PG_DSN"],embedding,"avalai:"+model,dim,args.schema)
    if args.command=="init":
        store.initialize()
        result={"status":"initialized"}
    elif args.command=="ingest":
        result=store.ingest(args.path,args.tenant,args.source,args.version,args.acl)
    elif args.command=="delete":
        result=store.delete(args.tenant,args.source,args.version)
    else:
        result=store.search(args.query,args.tenant,args.internal,args.k,args.mode)
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
