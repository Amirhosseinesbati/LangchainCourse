"""Task tools backed by actual SQLite; model proposals are not authorization."""
import argparse
import json
import os
import sqlite3


def init_db(db):
    db.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0 CHECK(done IN (0,1)))")
    db.commit()


def add_task(db,title):
    if not isinstance(title,str) or not title.strip():
        raise ValueError("title required")
    cursor=db.execute("INSERT INTO tasks(title) VALUES (?)",(title.strip(),))
    db.commit()
    return cursor.lastrowid


def list_tasks(db):
    return [{"id":i,"title":title,"done":bool(done)} for i,title,done in db.execute("SELECT id,title,done FROM tasks ORDER BY id")]


def complete_task(db,task_id,*,role,approved):
    if role!="editor": return "forbidden"
    if approved is not True: return "approval_required"
    if type(task_id) is not int or task_id<=0: return "invalid_id"
    with db:
        cursor=db.execute("UPDATE tasks SET done=1 WHERE id=? AND done=0",(task_id,))
        if cursor.rowcount: return "completed"
        row=db.execute("SELECT done FROM tasks WHERE id=?",(task_id,)).fetchone()
        return "already_completed" if row else "not_found"


def model_session(db,role,question):
    from dotenv import load_dotenv
    from langchain_openai import ChatOpenAI
    from langchain_core.tools import tool
    from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
    load_dotenv(".env")
    os.environ["LANGSMITH_TRACING"]="false"
    os.environ["LANGCHAIN_TRACING_V2"]="false"
    model=ChatOpenAI(model=os.getenv("AVALAI_MODEL","gpt-4.1-mini"),
                     api_key=os.environ["AVALAI_API_KEY"],base_url="https://api.avalai.ir/v1",
                     use_responses_api=False,max_tokens=120,max_retries=0,timeout=30)
    @tool
    def read_tasks() -> str:
        """List actual task identifiers, titles and completion status."""
        return json.dumps(list_tasks(db),ensure_ascii=False)

    @tool
    def propose_completion(task_id:int) -> str:
        """Ask the host to approve completion of exactly one task ID."""
        # Role and approval come only from the local host, never the model.
        if role!="editor": return "forbidden"
        if type(task_id) is not int or task_id<=0: return "invalid_id"
        task=next((t for t in list_tasks(db) if t["id"]==task_id),None)
        if not task: return "not_found"
        approval=input(f"Complete task {task_id}: {task['title']!r}? Type YES: ")=="YES"
        return complete_task(db,task_id,role=role,approved=approval)

    tools={t.name:t for t in ([read_tasks,propose_completion] if role=="editor" else [read_tasks])}
    bound=model.bind_tools(list(tools.values()))
    messages=[SystemMessage(content="Use tools for actual task state. A proposal is not a completed action. Never invent success."),HumanMessage(content=question)]
    seen=set()
    executed=0
    for _ in range(4):
        answer=bound.invoke(messages)
        messages.append(answer)
        calls=answer.tool_calls
        if answer.invalid_tool_calls:
            return "invalid_tool_call"
        if not calls:
            print("Model answer:",answer.content)
            return "model_finished"
        ids=[c["id"] for c in calls]
        if any(not i for i in ids) or len(set(ids))!=len(ids) or seen.intersection(ids):
            return "protocol_error"
        if executed+len(calls)>4: return "tool_limit"
        seen.update(ids)
        for call in calls:
            name,args=call["name"],call["args"]
            if name not in tools:
                result="forbidden_tool"
            elif name=="read_tasks" and args!={}:
                result="invalid_arguments"
            elif name=="propose_completion" and (set(args)!={"task_id"} or type(args["task_id"]) is not int):
                result="invalid_arguments"
            else:
                result=tools[name].invoke(args)
            messages.append(ToolMessage(content=result,tool_call_id=call["id"]))
            print("Tool result:",name,result)
            executed+=1
    return "round_limit"


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db",default=":memory:",help="Use an explicitly chosen local training database")
    parser.add_argument("--role",choices=["viewer","editor"],default="viewer")
    parser.add_argument("--question",help="Optional actual model request; up to four model calls")
    parser.add_argument("--add",help="Explicitly add one local task")
    args=parser.parse_args()
    db=sqlite3.connect(args.db)
    try:
        init_db(db)
        if args.db==":memory:":
            add_task(db,"Review notebook")
            add_task(db,"Write regression tests")
        if args.add:
            add_task(db,args.add)
        print("Before:",list_tasks(db))
        if args.question:
            print("Up to four paid model requests, max 120 output tokens each. Local writes require editor and separate approval.")
            if input("Type YES to continue: ")=="YES":
                try:
                    print("Status:",model_session(db,args.role,args.question))
                except Exception as exc:
                    print("Experiment aborted:",type(exc).__name__)
                    raise SystemExit(1) from None
        elif args.db==":memory:":
            # Demonstrate actual local state change on disposable data.
            print("Denied:",complete_task(db,1,role="viewer",approved=True))
            print("Approved local demo:",complete_task(db,1,role="editor",approved=True))
        print("Actual final state:",list_tasks(db))
    finally:
        db.close()


if __name__=="__main__":
    main()
