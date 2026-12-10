"""Read-only local MCP server; exposes no hosted files, shell, or network tools."""
from typing import Literal

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

server = MCPServer("Course Knowledge", version="1", log_level="WARNING")
CATALOG = {
    "sources": "Cite the source and version of each excerpt.",
    "budget": "Count each lookup against the allowed budget.",
}


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
def lookup(topic: Literal["sources", "budget"]) -> dict[str, str]:
    """Look up one approved, fixed teaching topic."""
    return {"topic":topic, "text":CATALOG[topic], "version":"demo-v1"}


@server.resource("course://policy", mime_type="text/plain")
def policy() -> str:
    """A fixed teaching policy, not a local filesystem path."""
    return "Read-only demonstration. The server exposes only published course fixtures."


@server.prompt()
def read_summary(topic: Literal["sources","budget"]) -> str:
    """Suggest a presentation instruction; not trusted authorization."""
    return f"Summarize the approved course note on {topic}; mention its source version."


if __name__ == "__main__":
    server.run(transport="stdio")
