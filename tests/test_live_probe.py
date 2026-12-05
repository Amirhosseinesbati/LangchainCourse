import unittest
from unittest.mock import patch
from types import SimpleNamespace as N
from scripts.live_probe import check_chat, check_responses, check_schema, check_stream, check_tools, pace_requests

class ProbeTests(unittest.TestCase):
    def test_chat_rejects_truncation(self):
        self.assertFalse(check_chat(N(choices=[N(finish_reason='length',message=N(content='OK'))])))
        self.assertTrue(check_chat(N(choices=[N(finish_reason='stop',message=N(content='OK'))])))

    def test_responses_requires_completion(self):
        self.assertFalse(check_responses(N(status='incomplete',output_text='OK')))
        self.assertTrue(check_responses(N(status='completed',output_text='OK')))

    def test_schema_requires_correct_value_and_type(self):
        def response(text):
            return N(choices=[N(finish_reason='stop',message=N(content=text))])
        self.assertTrue(check_schema(response('{"count":3}')))
        for text in ('{"count":true}', '{"count":2}', '{"count":3,"extra":1}', 'not json'):
            self.assertFalse(check_schema(response(text)))

    def test_stream_requires_finish(self):
        def chunk(text, finish=None):
            return N(choices=[N(delta=N(content=text),finish_reason=finish)])
        self.assertTrue(check_stream([chunk('O'),chunk('K','stop')]))
        self.assertFalse(check_stream([chunk('OK')]))

    def test_tools_requires_exact_single_valid_call(self):
        call=N(id='one',function=N(name='read_stock',arguments='{"sku":"BOOK"}'))
        def response(calls):
            return N(choices=[N(finish_reason='tool_calls',message=N(tool_calls=calls))])
        self.assertEqual(check_tools(response([call])), 'one')
        self.assertIsNone(check_tools(response([call,call])))
        call.function.arguments='{"sku":"OTHER"}'
        self.assertIsNone(check_tools(response([call])))

    def test_request_pacing_includes_follow_up_without_delaying_first_request(self):
        before_request = pace_requests(65)
        with patch("scripts.live_probe.perf_counter", side_effect=[10, 10, 13, 75, 141, 141]):
            with patch("scripts.live_probe.sleep") as wait:
                before_request(None)
                wait.assert_not_called()
                before_request(None)
                wait.assert_called_once_with(62)
                before_request(None)
                wait.assert_called_once_with(62)
