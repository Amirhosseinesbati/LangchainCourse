# حلقه تصمیم و عمل؛ بدون Framework اضافی

یک حلقه واقعی Model–Tool با سقف فراخوانی و توقف روشن بسازید.

## چرا حلقه لازم است؟
پاسخ یک مدل ممکن است به داده بیرونی وابسته باشد. به جای اینکه فقط یک رشته تولید کند، می‌تواند یک ابزار پیشنهاد دهد. پس از اجرای ابزار، مدل نتیجه را می‌بیند و تصمیم بعدی را می‌گیرد. تا زمانی که ابزار دیگری درخواست می‌کند، حلقه ادامه دارد؛ در نبود درخواست، پاسخ نهایی ممکن است آماده باشد.

فصل ۶ کتاب از الگوی Plan–Do و گراف model/tools استفاده می‌کند. در نسخه آموزشی این درس ابتدا حلقه Python را می‌سازیم تا مسیر پیام‌ها روشن باشد. بعداً در M08 همین منطق را با LangGraph و در M11 با middleware توسعه می‌دهیم. منطق نوشتنی را در این حلقه وارد نمی‌کنیم.

## بودجه و توقف
سقف مدل و سقف ابزار مستقل‌اند. در مثال ۴ بار فراخوانی مدل و ۶ اجرا حداکثر داریم. قبل از اجرای batch شناسه‌ها و بودجه را بررسی می‌کنیم. نبود tool_calls به معنای تکمیل طبیعی است تنها اگر پاسخ نهایی معتبر باشد. خروج با سقف بودجه نباید موفقیت تلقی شود.

| وضعیت | معنی |
|---|---|
| completed | پایان طبیعی با متن |
| round_limit | سقف فراخوانی مدل |
| tool_limit | سقف اجرای ابزار |
| protocol_error | شناسه یا قرارداد غلط |
| invalid_response | پاسخ نامعتبر |

## داده واقعی و شاهد
BOOK=3 و سیاست نمونه بازگشت ۱۴ روز است. تابع محلی این داده را واقعاً می‌خواند. مدل تصمیم واقعی می‌گیرد؛ ممکن است فقط یک ابزار را بخواند یا پاسخ اشتباه بدهد. بررسی کنید آیا هر دو شاهد لازم وجود دارند. پایان طبیعی به تنهایی تضمین تکمیل وظیفه نیست.

## forced-first
در کتاب، گره آغازین می‌تواند ابزار لازم را قبل از انتخاب مدل فراخوانی کند. برای retrieval الزامی یا کنترل وضعیت مفید است؛ برای عمل نوشتنی بدون مجوز مناسب نیست. در تمرین، خواندن قطعی را پیش از مدل قرار دهید و تعداد فراخوانی را مقایسه کنید.

## اجرای آزمایش

نوت‌بوک مستقل با SDK واقعی؛ .env خصوصی و RUN_LIVE=True فقط با دسترسی معتبر. حداکثر 4 فراخوانی در یک اجرای کامل، بدون retry خودکار. شواهد زنده تأیید نشده‌اند.

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
RUN_LIVE = False
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
if RUN_LIVE:
    load_dotenv(".env", override=False)
    model = ChatOpenAI(
        model=os.getenv("AVALAI_MODEL", "gpt-4.1-mini"),
        api_key=os.environ["AVALAI_API_KEY"],
        base_url="https://api.avalai.ir/v1",
        use_responses_api=False,
        max_tokens=120, max_retries=0, timeout=30,
    )
else:
    print("LIVE NOT RUN — no model response generated.")
```

### دو ابزار خواندنی

داده مصنوعی و توابع واقعی؛ هیچ نوشتن یا شبکه خارجی در ابزارها وجود ندارد.

```python
import json
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
@tool
def read_stock(sku: str) -> str:
    """Read a SKU inventory."""
    return json.dumps({"quantity":{"BOOK":3,"PEN":5}.get(sku)})
@tool
def read_policy(document: str) -> str:
    """Read a logical policy ID."""
    return {"returns":"Returns within 14 days."}.get(document,"not found")
tools = [read_stock, read_policy]
registry = {t.name:t for t in tools}
assert json.loads(read_stock.invoke({"sku":"BOOK"}))["quantity"] == 3
```

### تابع اجرا

نام را در registry کنترل می‌کنیم و schema ابزار را به خود SDK می‌سپاریم. خطای ابزار را کوتاه و ساختاریافته برمی‌گردانیم.

```python
def execute(call):
    if call.get("name") not in registry:
        return json.dumps({"error":"unknown_tool"})
    try:
        return registry[call["name"]].invoke(call["args"])
    except (ValueError,TypeError):
        return json.dumps({"error":"invalid_arguments"})
assert json.loads(execute({"name":"unknown","args":{}}))["error"] == "unknown_tool"
```

### حلقه واقعی

چهار فراخوانی مدل و حداکثر شش اجرای ابزار خواندنی. اینجا state همان messages است. پایان بودجه با پایان طبیعی تفاوت دارد.

```python
if RUN_LIVE:
    try:
        bound = model.bind_tools(tools)
        messages = [HumanMessage(content="How many BOOK items are available and what is the return policy? Use the tools.")]
        seen = set()
        tool_count = 0
        status = "round_limit"
        for _ in range(4):
            ai = bound.invoke(messages)
            messages.append(ai)
            if not ai.tool_calls:
                status = "completed" if ai.content and not ai.invalid_tool_calls else "invalid_response"
                print("Final:", ai.content)
                break
            ids = [call["id"] for call in ai.tool_calls]
            if ai.invalid_tool_calls or any(not x for x in ids) or len(set(ids)) != len(ids) or set(ids) & seen:
                status = "protocol_error"
                break
            if tool_count + len(ids) > 6:
                status = "tool_limit"
                break
            seen.update(ids)
            for call in ai.tool_calls:
                result = execute(call)
                messages.append(ToolMessage(content=result, tool_call_id=call["id"]))
                tool_count += 1
                print(call["name"], result)
        print("Status:", status, "executed tools:", tool_count)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### تست قطعی بودجه

برای فهم سقف دور، فقط یک شمارنده ساده را اجرا می‌کنیم. این تست کیفیت مدل نیست.

```python
rounds = 0
for _ in range(4):
    rounds += 1
assert rounds == 4
print("Bound:", rounds)
```

## خودآزمایی
پرسش را به فقط PEN تغییر دهید. پیش از اجرا تعیین کنید چه ابزاری لازم است و نتیجه واقعی مسیر را مقایسه کنید.

**معیار پاسخ:** برای PEN فقط خواندن موجودی کافی است. در نبود شاهد یا خروج سقف، تکمیل قطعی ادعا نمی‌شود.
