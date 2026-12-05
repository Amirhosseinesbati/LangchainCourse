"""Run a local WorkflowOS demonstration with no external service."""
from langgraph.types import Command
from .workflow import build_workflow

if __name__ == "__main__":
    ledger = set()
    app = build_workflow(ledger=ledger)
    config = {"configurable": {"thread_id": "demo-approval"}}
    waiting = app.invoke({"request_id": "R-001", "cents": 15000}, config)
    assert "__interrupt__" in waiting and not ledger
    print("Human review requested:", waiting["__interrupt__"][0].value)
    print("Result:", app.invoke(Command(resume=True), config))
    assert ledger == {"R-001"}
