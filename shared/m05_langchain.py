"""Real LangChain adapter with mocked HTTP, not live inference."""
import json
import httpx
from pydantic import BaseModel, ConfigDict, Field
from langchain_core.tools import tool
from langchain_core.messages import ToolMessage
from langchain_openai import ChatOpenAI
from shared.avalai import settings, client_kwargs
from shared.m05_tools import ToolPilot


class StockArgs(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    sku: str = Field(min_length=1,max_length=32)


def stock_tool(pilot):
    @tool(args_schema=StockArgs)
    def read_stock(sku: str) -> str:
        """Read quantity for one synthetic SKU; no write."""
        return json.dumps(pilot.dispatch("viewer","read_stock",{"sku":sku},"read-fixture"))
    return read_stock


def mock_tool_call():
    pilot = ToolPilot()
    try:
        read = stock_tool(pilot)
        requests = []
        def handler(request):
            if request.url.host != "api.avalai.ir" or request.url.path != "/v1/chat/completions":
                raise AssertionError("unexpected route")
            requests.append(json.loads(request.content))
            return httpx.Response(200,json={
                "id":"fixture","object":"chat.completion","created":0,"model":"gpt-4.1-mini",
                "choices":[{"index":0,"finish_reason":"tool_calls","message":{"role":"assistant","content":None,
                    "tool_calls":[{"id":"call-1","type":"function","function":{"name":"read_stock","arguments":'{"sku":"BOOK"}'}}]}}],
                "usage":{"prompt_tokens":12,"completion_tokens":8,"total_tokens":20}
            })
        cfg=settings({"AVALAI_LIVE":"1","AVALAI_API_KEY":"fixture-only"})
        with httpx.Client(transport=httpx.MockTransport(handler),trust_env=False) as client:
            model=ChatOpenAI(model=cfg.model,**client_kwargs(cfg),http_client=client,use_responses_api=False,max_tokens=120)
            msg=model.bind_tools([read]).invoke("Read BOOK stock")
        call=msg.tool_calls[0]
        if call["name"] != read.name:
            raise ValueError("unexpected tool")
        result=read.invoke(call["args"])
        return msg,ToolMessage(content=result,tool_call_id=call["id"]),requests
    finally:
        pilot.close()
