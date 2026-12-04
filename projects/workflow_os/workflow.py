"""WorkflowOS: local request routing with a replayable human review checkpoint."""
from operator import add
from typing import Annotated, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt


class Request(TypedDict, total=False):
    request_id: str
    cents: int
    status: str
    history: Annotated[list[str], add]


def build_workflow(checkpointer=None, ledger=None):
    """Use a trusted caller's unique thread ID per request. Supply durable
    storage and an atomic ledger before adapting this sample for production.
    """
    ledger = set() if ledger is None else ledger

    def classify(state):
        cents = state["cents"]
        if type(cents) is not int or cents < 0 or not state["request_id"].strip():
            raise ValueError("valid amount in cents and request ID required")
        return {"history": ["classified"]}

    def review(state):
        approval = interrupt({"request_id": state["request_id"], "cents": state["cents"]})
        if type(approval) is not bool:
            raise ValueError("review result must be a boolean")
        return {"status": "approved" if approval else "rejected", "history": ["reviewed"]}

    def auto(_):
        return {"status": "approved", "history": ["auto-approved"]}

    def finalize(state):
        if state["status"] == "approved":
            ledger.add(state["request_id"])
            return {"status": "recorded", "history": ["recorded"]}
        return {"history": ["not-recorded"]}

    graph = StateGraph(Request)
    for name, node in (("classify", classify), ("review", review), ("auto", auto), ("finalize", finalize)):
        graph.add_node(name, node)
    graph.add_edge(START, "classify")
    graph.add_conditional_edges("classify", lambda s: "review" if s["cents"] >= 10000 else "auto",
                                {"review": "review", "auto": "auto"})
    graph.add_edge("auto", "finalize")
    graph.add_edge("review", "finalize")
    graph.add_edge("finalize", END)
    return graph.compile(checkpointer=InMemorySaver() if checkpointer is None else checkpointer)
