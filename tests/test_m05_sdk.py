import importlib.util
import os
import unittest
HAS = importlib.util.find_spec("langchain") is not None
if os.getenv("COURSE_REQUIRE_LANGCHAIN") == "1" and not HAS:
    raise RuntimeError("SDK environment required")


@unittest.skipUnless(HAS,"Install M04 SDK environment")
class ToolSDKTests(unittest.TestCase):
    def test_tool_schema_and_execution(self):
        import json
        from shared.m05_tools import ToolPilot
        from shared.m05_langchain import stock_tool
        p=ToolPilot()
        self.addCleanup(p.close)
        t=stock_tool(p)
        self.assertIn("sku",t.args)
        self.assertEqual(json.loads(t.invoke({"sku":"BOOK"}))["data"]["quantity"],3)

    def test_mock_tool_call(self):
        import json
        from shared.m05_langchain import mock_tool_call
        msg,result,requests=mock_tool_call()
        self.assertEqual(msg.tool_calls[0]["id"],result.tool_call_id)
        self.assertEqual(json.loads(result.content)["data"]["quantity"],3)
        self.assertEqual(requests[0]["tools"][0]["function"]["name"],"read_stock")
