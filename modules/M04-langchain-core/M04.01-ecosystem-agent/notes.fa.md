# از یک تابع ساده تا اولین ایجنت

یک ابزار خواندنی واقعی بسازید و تصمیم مدل و اجرای runtime را مشاهده کنید.

## چرا Framework؟
در M03 قرارداد HTTP را دیدیم. زمانی که چند جزء داریم، رابط مشترک ترکیب و مشاهده اجرا را آسان می‌کند. langchain-core پیام‌ها، Runnable و ابزار را فراهم می‌کند؛ LangChain هارنس create_agent، LangGraph ارکستراسیون stateful و LangSmith ابزار ردیابی و ارزیابی است. Deep Agents امکانات سطح بالاتر را روی هارنس فراهم می‌کند. برای lookup ساده نیازی به همه این اجزا نیست.

## معماری و مرز مسئولیت
| جزء | کار |
|---|---|
| Model | تولید پاسخ و پیشنهاد ابزار |
| Tool | اجرای تابع مجاز |
| Harness | دستور، ابزار و کنترل رفتار |
| Runtime | مدیریت جریان و state |
| Evaluation | بررسی نتیجه و مسیر اجرا |

در مدل ساده، ایجنت از مدل و هارنس ساخته می‌شود. در runtime، پیشنهاد ابزار از مدل دریافت، تابع اجرا و نتیجه به مدل برگردانده می‌شود. ابزار محلی این درس فقط خواندن موجودی است؛ داده نمونه مصنوعی است، اما کد و SDK واقعی هستند.

## مثال حل‌شده
موجودی BOOK برابر ۳ و PEN برابر ۵ است. فراخوانی مستقیم read_stock برای BOOK رشته 3 برمی‌گرداند. این نتیجه محلی مستقل از مدل است. در حالت زنده، مدل ممکن است tool_call پیشنهاد دهد یا ندهد؛ مسیر را مشاهده کنید و نتیجه‌گیری را بر اساس ToolMessage انجام دهید. هیچ متن نهایی از پیش ساخته نشده است.

## نکته نسخه
کتاب فصل نخست Runnable و LCEL را معرفی می‌کند؛ create_agent از رابط‌های فعلی نسل v1 است و مکمل کتاب محسوب می‌شود. برخی APIهای نسل قبلی به langchain-classic منتقل شده‌اند. از کپی import قدیمی بدون بررسی نسخه خودداری کنید.

## مرور و تصمیم معماری
اگر سؤال یک lookup قطعی است، تابع مستقیم کافی است. اگر مدل باید از میان ابزارها با توجه به درخواست انتخاب کند، agent مفید می‌شود. پیچیدگی و قابلیت مشاهده را در زمان نیاز اضافه کنید. recursion_limit سقف هزینه نیست؛ کنترل گام و بودجه در درس‌های آینده جدا بررسی می‌شوند.

## اجرای آزمایش

محیط SDK M04 را نصب کنید. فایل .env خصوصی و اجرای سلول API پس از تنظیم کلید فقط هنگام اجرای آگاهانه؛ از چاپ کلید یا trace خودداری کنید. مسیر مدل در این درس Chat Completions است. دسترسی مدل/route تأیید نشده.

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
load_dotenv(".env", override=False)
model = ChatOpenAI(
    model=os.getenv("AVALAI_MODEL", "gpt-4.1-mini"),
    api_key=os.environ["AVALAI_API_KEY"],
    base_url="https://api.avalai.ir/v1",
    use_responses_api=False,
    max_tokens=120, max_retries=0, timeout=30,
)
```

### تابع کافی است؟

اگر سؤال فقط درباره موجودی مشخص است، Python کافی است. موجودی مصنوعی است اما خواندن و اجرای تابع واقعی‌اند.

```python
inventory = {"BOOK": 3, "PEN": 5}
def lookup(sku):
    return inventory.get(sku)
print(lookup("BOOK"))
assert lookup("BOOK") == 3
```

### ابزار واقعی

decorator و type hint قرارداد ابزار را می‌سازند؛ جزئیات در M05.

```python
from langchain_core.tools import tool
@tool
def read_stock(sku: str) -> str:
    """Read the inventory quantity for one SKU."""
    value = lookup(sku)
    return str(value) if value is not None else "unknown"
print(read_stock.name, read_stock.args)
assert read_stock.invoke({"sku": "PEN"}) == "5"
```

### اولین ایجنت با مدل واقعی

مدل می‌تواند ابزار را انتخاب کند. ابزار فقط خواندنی است. recursion_limit=8 سقف گام گراف است، نه سقف دقیق درخواست یا هزینه؛ آزمایش را فقط با بودجه مناسب اجرا کنید.

```python
from langchain.agents import create_agent
agent = create_agent(
    model=model, tools=[read_stock],
    system_prompt="Use the inventory tool for stock questions. Never invent quantities.",
)
sku = "BOOK"
state = agent.invoke(
    {"messages": [{
        "role": "user",
        "content": f"How many {sku} items are available?",
    }]},
    config={"recursion_limit":8},
)
for message in state["messages"]:
    print(message.type, message.content)
    if getattr(message, "tool_calls", None):
        print("Proposed calls:", message.tool_calls)
```

### شاهد اجرا

متن نهایی با نتیجه واقعی ابزار یکی نیست. اگر مدل ابزار را فراخوانی نکرده، از موفقیت اجرای ابزار حرف نزنید.

```python
tool_results = [m for m in state["messages"] if m.type == "tool"]
print("Actual tool results:", [m.content for m in tool_results])
inventory_call_ids = {
    call["id"]
    for message in state["messages"] if message.type == "ai"
    for call in message.tool_calls
    if call["name"] == read_stock.name and call["args"] == {"sku": sku}
}
expected = str(lookup(sku))
print("Tool read correct:", any(
    m.tool_call_id in inventory_call_ids and m.content == expected
    for m in tool_results
))
print("Final answer:", state["messages"][-1].content)
```

### تمرین بدون هزینه

منطق دامنه را مستقل از ایجنت اجرا کنید. مدل برای lookup مشخص ضروری نیست.

```python
assert read_stock.invoke({"sku":"BOOK"}) == "3"
assert read_stock.invoke({"sku":"UNKNOWN"}) == "unknown"
```

## خودآزمایی
پرسش BOOK را با PEN جایگزین کنید و بررسی کنید ابزار واقعاً مقدار ۵ را خوانده است؛ فقط متن نهایی را معیار نگیرید.

**معیار پاسخ:** نتیجه ToolMessage باید ۵ باشد؛ نبود فراخوانی ابزار یک شکست در این وظیفه است.


## نکته تکمیلی برای مرور

مقدار ۳ برای BOOK از تابع محلی می‌آید. اگر ToolMessage دارای ۳ باشد هنوز باید شناسه و آرگومان ابزار و پاسخ نهایی را بررسی کرد؛ وجود عدد درست به تنهایی شاهد کامل انجام وظیفه نیست. recursion_limit سقف گام گراف است، نه سقف دقیق تعداد درخواست پولی. جزئیات LangGraph و هارنس به ماژول‌های بعد منتقل شده‌اند.
