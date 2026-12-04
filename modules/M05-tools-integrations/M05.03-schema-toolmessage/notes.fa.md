# قرارداد ابزار و ارتباط نتیجه با درخواست

schema واقعی ابزار، آرگومان پیشنهادی مدل و ToolMessage متناظر را از ابتدا اجرا کنید.

## Schema چه چیزی را تضمین می‌کند؟
نام، description و parameters اطلاعات لازم برای پیشنهاد ابزار را فراهم می‌کنند. JSON Schema نوع و قید آرگومان را توضیح می‌دهد. strict در مسیر سازگار احتمال آرگومان خارج از قرارداد را کم می‌کند؛ اعتبارسنجی محلی همچنان لازم است. در strict schema سازگار، همه properties در required و additionalProperties=false لازم‌اند؛ قیود و nullable را مطابق مدل/route بررسی کنید.

## مثال دو فراخوانی
دو درخواست خواندن BOOK و PEN ممکن است از یک پاسخ مدل به دست آیند. هر call شناسه جدا دارد. اگر نتیجه PEN زودتر آماده شد، آن را با id خودش برگردانید، نه با ترتیب یا نام تابع. ToolMessage یک نتیجه اجرا را حمل می‌کند؛ پیام ai پیشین شامل پیشنهادها باید در تاریخچه بماند.

| درخواست | نتیجه واقعی محلی | رابطه |
|---|---|---|
| SKU=BOOK | quantity=3 | همان call id |
| SKU=PEN | quantity=5 | همان call id |

این اعداد از داده محلی خوانده می‌شوند، نه از استنتاج مدل. شناسه‌های آزمایش live فقط بعد از اجرا معلوم‌اند. در streaming، قطعه‌های آرگومان JSON را تا تکمیل جمع کنید. اجرای آرگومان ناقص نادرست است.

## نکته مسیر
در Chat Completions شناسه tool_call_id و در Responses شناسه call_id نتیجه را به درخواست مرتبط می‌کند. اگر مدل tool_call نداد یا malformed بود، آزمایش را موفق اعلام نکنید. در حلقه چندمرحله‌ای M05.04 امکان ادامه تا پایان را اضافه می‌کنیم.

## اجرای آزمایش

نوت‌بوک مستقل با SDK واقعی؛ .env خصوصی و RUN_LIVE=True فقط با دسترسی معتبر. حداکثر 2 فراخوانی در یک اجرای کامل، بدون retry خودکار. شواهد زنده تأیید نشده‌اند.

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

### قرارداد ابزار

قید نوع و طول را با Pydantic واقعی تعریف می‌کنیم. داده محلی محدود و خواندنی است.

```python
import json
from pydantic import BaseModel, ConfigDict, Field
from langchain_core.tools import tool
class StockArgs(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    sku: str = Field(min_length=1, max_length=32)
@tool(args_schema=StockArgs)
def read_stock(sku: str) -> str:
    """Read the inventory of one SKU."""
    value = {"BOOK":3, "PEN":5}.get(sku)
    return json.dumps({"quantity":value, "ok":value is not None})
print(StockArgs.model_json_schema())
assert json.loads(read_stock.invoke({"sku":"BOOK"}))["quantity"] == 3
```

### درخواست واقعی ابزار

مدل ممکن است هر دو SKU را جدا فراخوانی کند یا همه را در یک مرحله درخواست نکند. تصمیم از قبل ساخته نشده است.

```python
if RUN_LIVE:
    try:
        from langchain_core.messages import HumanMessage, ToolMessage
        history = [HumanMessage(content="Read the stock of BOOK and PEN. Use the tool for both.")]
        bound = model.bind_tools([read_stock])
        ai = bound.invoke(history)
        print(ai.tool_calls)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### بررسی و اجرای هر فراخوانی

قبل از اجرای ابزار، idهای تکراری یا نام غیرمجاز را رد کنید. نتیجه هر درخواست با همان id برمی‌گردد.

```python
if RUN_LIVE:
    try:
        ids = [call["id"] for call in ai.tool_calls]
        if not ids or any(not x for x in ids) or len(set(ids)) != len(ids):
            raise ValueError("No calls or invalid call IDs")
        history.append(ai)
        for call in ai.tool_calls:
            if call["name"] != read_stock.name:
                raise ValueError("Unknown tool")
            args = StockArgs.model_validate(call["args"])
            value = read_stock.invoke(args.model_dump())
            message = ToolMessage(content=value, tool_call_id=call["id"])
            history.append(message)
            print(message.tool_call_id, message.content)
        final = model.invoke(history)
        print("Final:", final.content)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### تمرین correlation بدون مدل

نمونه پیام برای تست قرارداد؛ این شناسه از اجرای مدل واقعی نیست.

```python
from langchain_core.messages import ToolMessage
a = ToolMessage(content=read_stock.invoke({"sku":"BOOK"}), tool_call_id="test-a")
b = ToolMessage(content=read_stock.invoke({"sku":"PEN"}), tool_call_id="test-b")
by_id = {m.tool_call_id: json.loads(m.content)["quantity"] for m in [b,a]}
assert by_id == {"test-a":3, "test-b":5}
print(by_id)
```

## خودآزمایی
فراخوانی دو SKU را مشاهده کنید. اگر فقط یکی خوانده شد، ادعای تکمیل هر دو را نپذیرید؛ test-a و test-b را جابه‌جا و correlation را بررسی کنید.

**معیار پاسخ:** شناسه هر درخواست مستقل است؛ نام یکسان ابزار کافی نیست.
