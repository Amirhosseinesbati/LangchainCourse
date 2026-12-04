"""Instructor-only live capability checks, not student notebook code.
Run from the course root: python -m scripts.live_probe --help
No credentials or response bodies are printed or persisted.
"""
import argparse
import base64
from datetime import datetime, timezone
from getpass import getpass
from importlib.metadata import version
from io import BytesIO
import json
import logging
import os
import sys
from time import perf_counter, sleep


def check_chat(response, expected="OK"):
    if not response.choices:
        return False
    choice = response.choices[0]
    return choice.finish_reason == "stop" and (choice.message.content or "").strip() == expected


def check_responses(response):
    return response.status == "completed" and (response.output_text or "").strip() == "OK"


def check_schema(response):
    if not response.choices or response.choices[0].finish_reason != "stop":
        return False
    try:
        value = json.loads(response.choices[0].message.content)
    except (ValueError, TypeError):
        return False
    return isinstance(value, dict) and set(value) == {"count"} and type(value["count"]) is int and value["count"] == 3


def check_stream(chunks):
    text, finish = [], None
    for chunk in chunks:
        if chunk.choices:
            choice = chunk.choices[0]
            text.append(choice.delta.content or "")
            if choice.finish_reason is not None:
                finish = choice.finish_reason
    return finish == "stop" and "".join(text).strip() == "OK"


def check_tools(response):
    if not response.choices:
        return None
    choice = response.choices[0]
    calls = choice.message.tool_calls or []
    if choice.finish_reason != "tool_calls" or len(calls) != 1:
        return None
    call = calls[0]
    try:
        args = json.loads(call.function.arguments)
    except (ValueError, TypeError):
        return None
    if call.function.name != "read_stock" or args != {"sku": "BOOK"} or not call.id:
        return None
    return call.id


SCHEMA = {"type": "object", "properties": {"count": {"type": "integer"}}, "required": ["count"], "additionalProperties": False}
TOOL = {"type": "function", "function": {"name": "read_stock", "description": "Read stock for one product", "parameters": {"type": "object", "properties": {"sku": {"type": "string"}}, "required": ["sku"], "additionalProperties": False}}}
BUDGET = {"chat": 1, "responses": 1, "schema": 1, "stream": 1, "tools": 2, "vision": 1}


def probe(client, model, name):
    messages = [{"role": "user", "content": "Reply exactly OK, without punctuation."}]
    def chat(messages=messages, **extra):
        return client.chat.completions.create(model=model, messages=messages, max_completion_tokens=120, **extra)
    if name == "chat":
        return check_chat(chat())
    if name == "responses":
        return check_responses(client.responses.create(model=model, input=messages[0]["content"], max_output_tokens=120))
    if name == "schema":
        return check_schema(chat([{"role":"user","content":"Return a JSON object with count equal to 3."}], response_format={"type":"json_schema","json_schema":{"name":"count_result","strict":True,"schema":SCHEMA}}))
    if name == "stream":
        with chat(stream=True) as stream:
            return check_stream(stream)
    if name == "tools":
        messages = [{"role":"user","content":"Read stock of BOOK using read_stock. Return only the quantity after the tool result."}]
        response = chat(messages, tools=[TOOL], tool_choice={"type":"function","function":{"name":"read_stock"}})
        call_id = check_tools(response)
        if call_id is None:
            return False
        call = response.choices[0].message.tool_calls[0]
        # Execute a real, local read of the synthetic inventory, never an arbitrary action.
        quantity = {"BOOK": 3}[json.loads(call.function.arguments)["sku"]]
        messages.extend([{"role":"assistant","content":response.choices[0].message.content,"tool_calls":[{"id":call_id,"type":"function","function":{"name":call.function.name,"arguments":call.function.arguments}}]}, {"role":"tool","tool_call_id":call_id,"content":str(quantity)}])
        return check_chat(chat(messages), "3")
    if name == "vision":
        from PIL import Image, ImageDraw
        image = Image.new("RGB", (480, 320), "white")
        draw = ImageDraw.Draw(image)
        draw.rectangle((100, 160, 190, 280), fill="#B44C42")
        draw.rectangle((280, 50, 370, 280), fill="#2949AC")
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        url = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")
        messages = [{"role":"user","content":[{"type":"text","text":"Which bar is taller? Reply exactly blue or red, lowercase."},{"type":"image_url","image_url":{"url":url}}]}]
        return check_chat(chat(messages), "blue")
    raise ValueError("Unknown capability")


def pace_requests(gap_seconds):
    last_start = None

    def before_request(_request):
        nonlocal last_start
        now = perf_counter()
        if last_start is not None:
            delay = gap_seconds - (now - last_start)
            if delay > 0:
                sleep(delay)
        last_start = perf_counter()

    return before_request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checks", nargs="+", choices=list(BUDGET), default=["chat"])
    parser.add_argument("--model", default=os.environ.get("AVALAI_MODEL", "gpt-4.1-mini"))
    parser.add_argument("--request-gap-seconds", type=int, default=0,
                        help="Minimum gap between request starts, including tool follow-ups")
    args = parser.parse_args()
    if args.request_gap_seconds < 0:
        parser.error("--request-gap-seconds must be nonnegative")
    selected = list(dict.fromkeys(args.checks))
    if not sys.stdin.isatty():
        print("Use an interactive private local terminal.")
        return 2
    from shared.avalai import settings, client_kwargs
    import httpx
    from openai import OpenAI
    endpoint = os.environ.get("AVALAI_BASE_URL", "https://api.avalai.ir/v1")
    # Validate destination before asking for the credential.
    settings({"AVALAI_BASE_URL":endpoint,"AVALAI_MODEL":args.model})
    if input(f"Send up to {sum(BUDGET[x] for x in selected)} paid requests, each capped at 120 output tokens? Type YES: ") != "YES":
        return 0
    key = getpass("Temporary AvalAI key (not stored): ").strip()
    if not key:
        return 2
    cfg = settings({"AVALAI_LIVE":"1","AVALAI_API_KEY":key,"AVALAI_BASE_URL":endpoint,"AVALAI_MODEL":args.model})
    logging.disable(logging.CRITICAL)
    failed = False
    hooks = {"request": [pace_requests(args.request_gap_seconds)]}
    with httpx.Client(trust_env=False, follow_redirects=False, timeout=30.0, event_hooks=hooks) as transport:
        with OpenAI(**client_kwargs(cfg), http_client=transport) as client:
            for name in selected:
                start = perf_counter()
                evidence = {"check":name,"model":cfg.model,"endpoint":cfg.base_url,"sdk":version("openai"),"date":datetime.now(timezone.utc).isoformat()}
                rate_limited = False
                try:
                    passed = probe(client, cfg.model, name)
                    evidence["status"] = "verified" if passed else "response_check_failed"
                except Exception as exc:
                    passed = False
                    status = getattr(exc,"status_code",None)
                    evidence.update(status="attempted_failed",error_type=type(exc).__name__,http_status=status if isinstance(status,int) else None)
                    rate_limited = status == 429
                    if rate_limited:
                        retry_after = exc.response.headers.get("retry-after", "")
                        if retry_after.isascii() and retry_after.isdecimal() and len(retry_after) <= 9:
                            evidence["retry_after_seconds"] = int(retry_after)
                failed |= not passed
                evidence["seconds"] = round(perf_counter()-start,3)
                print(json.dumps(evidence,ensure_ascii=False))
                if rate_limited:
                    break
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
