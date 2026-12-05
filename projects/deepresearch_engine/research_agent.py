"""Use the real Deep Agents harness to run one approved local research report."""
import json
from threading import Lock

from deepagents import create_deep_agent
from deepagents.backends import StateBackend
from langchain.tools import tool
from langchain_core.messages import AIMessage, ToolMessage

from .research import research, verify_citations
from .runtime_smoke import FixtureChat, planned_call


def build_agent(model, approved_topics, retrieval_budget):
    """The host binds the scope and budget before execution, never from model text."""
    lock = Lock()
    used = False
    plan = tuple(approved_topics)

    @tool
    def make_research_report() -> dict:
        """Create a report from the pre-approved teaching corpus."""
        nonlocal used
        with lock:
            if used:
                return {"error": "Report already requested for this run"}
            used = True
        return research(plan, retrieval_budget)

    return create_deep_agent(model=model, backend=StateBackend(), tools=[make_research_report],
                             system_prompt="Read the approved training evidence, then stop.")


def inspect_run():
    model = FixtureChat(responses=[
        planned_call("make_research_report", {}, "report-1"),
        planned_call("make_research_report", {}, "report-repeat"),
        AIMessage(content="A textual draft alone cannot substitute for evidence."),
    ])
    graph = build_agent(model, ("retrieval", "budget", "review"), 2)
    result = graph.invoke(
        {"messages":[{"role":"user","content":"Check the approved topics."}]},
        config={"recursion_limit":12},
    )
    messages = {m.tool_call_id:m for m in result["messages"] if isinstance(m,ToolMessage)}
    first = json.loads(messages["report-1"].content)
    verify_citations(first)
    assert first["lookup_count"] == 2 and first["status"] == "incomplete"
    assert first["gaps"] == [{"topic":"review","reason":"budget"}]
    assert "already requested" in json.loads(messages["report-repeat"].content)["error"]
    return first


if __name__ == "__main__":
    print(json.dumps(inspect_run(),indent=2))
