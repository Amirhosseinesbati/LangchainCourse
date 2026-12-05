"""Model may propose, but cannot review or apply a write."""
from uuid import uuid4

from langchain.agents import create_agent
from langchain.tools import ToolRuntime, tool

from .desk import Actor, Desk


def build_agent(model, desk: Desk, *, new_request_id=uuid4):
    @tool
    def propose_note(ticket: str, note: str, runtime: ToolRuntime[Actor]) -> dict[str, str]:
        """Create a pending proposal for a support note. Never apply the write."""
        request_id = str(new_request_id())
        status = desk.propose(runtime.context, request_id, ticket, note)
        return {"proposal_id": request_id, "status": status}

    return create_agent(
        model, tools=[propose_note], context_schema=Actor,
        system_prompt="Propose notes but never claim they were applied before human review.",
    )
