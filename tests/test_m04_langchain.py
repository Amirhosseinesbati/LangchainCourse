import importlib.util
import os
import unittest

HAS_LANGCHAIN = importlib.util.find_spec("langchain") is not None
REQUIRED = os.environ.get("COURSE_REQUIRE_LANGCHAIN") == "1"
if REQUIRED and not HAS_LANGCHAIN:
    raise RuntimeError("LangChain environment required")


@unittest.skipUnless(HAS_LANGCHAIN, "Install the separate M04 SDK environment")
class LangChainTests(unittest.TestCase):
    def test_agent_tool_preview(self):
        from shared.m04_core import preview_agent
        result = preview_agent()
        self.assertEqual(result["messages"][-1].content, "Stock: 3")
        self.assertTrue(any(m.type == "tool" and m.content == "3" for m in result["messages"]))

    def test_chat_mock_request(self):
        from shared.m04_core import mock_gateway
        answer, requests = mock_gateway()
        self.assertEqual(answer.content, "fixture response")
        self.assertEqual(len(requests), 1)
        self.assertEqual(requests[0]["path"], "/v1/chat/completions")
        self.assertEqual(requests[0]["body"]["model"], "gpt-4.1-mini")
        self.assertEqual(requests[0]["body"]["max_completion_tokens"], 120)

    def test_message_tool_correlation(self):
        from shared.m04_core import example_messages
        history = example_messages()
        self.assertEqual(history[-2].tool_calls[0]["id"], history[-1].tool_call_id)

    def test_prompt_parser(self):
        from shared.m04_core import ticket_chain
        self.assertEqual(ticket_chain().invoke({"ticket":"خطای ورود"}), {"category":"technical","urgent":False})

    def test_runnable_batch_and_async(self):
        import asyncio
        from shared.m04_core import arithmetic_chain
        chain = arithmetic_chain()
        self.assertEqual(chain.batch([1,2,3]), [4,6,8])
        self.assertEqual(asyncio.run(chain.ainvoke(4)), 10)

    def test_parallel_branch(self):
        from shared.m04_core import parallel_summary, route_ticket
        self.assertEqual(parallel_summary().invoke("abc"), {"length":3,"upper":"ABC"})
        self.assertEqual(route_ticket().invoke("پرداخت"), "billing")
        self.assertEqual(route_ticket().invoke("ساعت کار"), "other")

    def test_stream_retry_fallback(self):
        from shared.m04_core import resilience_demo
        result = resilience_demo()
        self.assertEqual(result["chunks"], ["A","B","C"])
        self.assertEqual(result["retry_calls"], 2)
        self.assertEqual(result["fallback"], "local fallback")
        self.assertEqual(result["retried"], "recovered")
        self.assertGreaterEqual(result["ends"], 1)
