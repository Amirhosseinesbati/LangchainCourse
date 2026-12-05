"""Offline smoke test for the separate M13 Deep Agents SDK environment."""
from importlib.metadata import version
import json

from deepagents import create_deep_agent
from deepagents.backends import StateBackend
from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage, ToolMessage


class FixtureChat(FakeMessagesListChatModel):
    # Script only the model's calls; actual harness executes the tools.
    def bind_tools(self, tools, **kwargs):
        names = {tool.name for tool in tools}
        assert {"write_file", "read_file"} <= names, names
        assert "execute" not in names
        return self


def planned_call(name, args, call_id):
    return AIMessage(content="", tool_calls=[{"name": name, "args": args, "id": call_id}])


def check():
    model = FixtureChat(responses=[
        planned_call("write_file", {"file_path":"/notes.md", "content":"fixture evidence [Q1]"}, "write-note"),
        planned_call("read_file", {"file_path":"/notes.md"}, "read-note"),
        AIMessage(content="Checked the local artifact."),
    ])
    graph = create_deep_agent(model=model, backend=StateBackend(), subagents=[])
    output = graph.invoke({"messages":[{"role":"user","content":"Write and read the training artifact."}]},
                          config={"recursion_limit":12})
    evidence = {m.tool_call_id:m for m in output["messages"] if isinstance(m,ToolMessage)}
    assert set(evidence) == {"write-note","read-note"}
    assert "fixture evidence [Q1]" in evidence["read-note"].content
    assert evidence["write-note"].status == evidence["read-note"].status == "success"
    return {"deepagents":version("deepagents"), "langchain":version("langchain"),
            "backend":"StateBackend", "verified_tool_calls":sorted(evidence)}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
