"""Two commands in separate processes prove restart and replay behavior."""
import argparse
from pathlib import Path
from langgraph.types import Command
from .persistence import open_workflow


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["start","approve","reject","status"])
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--request", required=True)
    args=parser.parse_args()
    args.data.mkdir(parents=True,exist_ok=True)
    with open_workflow(args.data/"checkpoints.db",args.data/"ledger.db") as (app,ledger):
        config={"configurable":{"thread_id":args.request}}
        if args.step=="start":
            if app.get_state(config).values: parser.error("request already exists")
            result=app.invoke({"request_id":args.request,"cents":15000},config)
        elif args.step in {"approve","reject"}:
            if not app.get_state(config).next: parser.error("no pending review")
            result=app.invoke(Command(resume=args.step=="approve"),config)
        else:
            result=app.get_state(config).values
        print(result)
        print("Recorded:", sorted(ledger.completed()))


if __name__=="__main__":
    main()
