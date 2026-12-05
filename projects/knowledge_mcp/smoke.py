"""Exercise a real local stdio MCP session with the pinned Python SDK."""
import asyncio
import json
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check():
    proc = StdioServerParameters(command=sys.executable,
                                 args=["-I", str(Path(__file__).with_name("server.py").resolve())],
                                 env={"PYTHONUTF8":"1"})
    async with stdio_client(proc) as (read, write):
        async with ClientSession(read, write, read_timeout_seconds=5) as session:
            initialized = await session.initialize()
            assert initialized.server_info.name == "Course Knowledge"
            tools = await session.list_tools()
            resources = await session.list_resources()
            prompts = await session.list_prompts()
            assert [v.name for v in tools.tools] == ["lookup"]
            assert str(resources.resources[0].uri) == "course://policy"
            assert [v.name for v in prompts.prompts] == ["read_summary"]
            result = await session.call_tool("lookup", {"topic":"sources"})
            assert not result.is_error and result.structured_content["version"] == "demo-v1"
            invalid = await session.call_tool("lookup", {"topic":"not-in-catalog"})
            assert invalid.is_error
            source = await session.read_resource("course://policy")
            assert "Read-only demonstration" in source.contents[0].text
            prompt = await session.get_prompt("read_summary", {"topic":"budget"})
            assert "budget" in prompt.messages[0].content.text
            return {"protocol_version":initialized.protocol_version,
                    "tools":len(tools.tools),"resources":len(resources.resources),"prompts":len(prompts.prompts)}


if __name__ == "__main__":
    print(json.dumps(asyncio.run(check()),indent=2))
