# درخواست ابزار، اجرای واقعی و شاهد

یک مدل واقعی را به تابع خواندنی متصل کنید و قبل و بعد از اجرای ابزار را مشاهده کنید.

## مدل پیشنهاد می‌دهد، برنامه اجرا می‌کند
Tool Calling با فراخوانی تابع Python یکسان نیست. مدل نام و آرگومان را پیشنهاد می‌دهد. برنامه تصمیم می‌گیرد آیا نام مجاز است، داده معتبر است و اجرای آن مجاز است. سپس تابع اجرا و نتیجه به مدل برگردانده می‌شود. برای ابزار hosted ممکن است اجرای سرویس متفاوت باشد؛ این درس ابزار سفارشی برنامه را بررسی می‌کند.

## مثال موجودی
BOOK=3 و PEN=5. تابع read_stock فقط داده را می‌خواند. اگر مدل ابزار را فراخوانی نکند، پاسخ آن شاهد موجودی نیست. در آزمایش واقعی نوت‌بوک، tool_calls مدل، نتیجه اجرا و پاسخ نهایی جدا مشاهده می‌شوند. در مثال نوشتنی محلی، متن «رزرو شد» هیچ اثری ایجاد نمی‌کند؛ تغییر state فقط پس از فراخوانی مجاز تابع رخ می‌دهد.

| مرحله | شاهد |
|---|---|
| پیشنهاد | نام، args و call id |
| بررسی | نام ثبت‌شده و ورودی معتبر |
| اجرا | نتیجه واقعی تابع |
| پاسخ | تفسیر نتیجه توسط مدل |

## دو قرارداد API
Chat Completions از tool_calls و پیام tool با tool_call_id استفاده می‌کند. Responses از function_call و function_call_output با call_id استفاده می‌کند. در ادامه دستی Responses آیتم‌های موردنیاز پاسخ پیشین را نگه دارید. این قراردادها را مخلوط نکنید. M05.03 جزئیات Schema و M05.04 حلقه را توسعه می‌دهند.

## مرور
توصیف موفقیت مدل را با موفقیت عمل یکی ندانید. برای عملیات حساس کنترل مجوز و تأیید انسانی ضروری است. داده نتیجه ابزار نیز نامطمئن است؛ به دستورهای درون آن اختیار اجرای عمل ندهید.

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

### تابع قطعی و state

مدل نباید عدد موجودی را حدس بزند. موجودی نمونه است ولی خواندن واقعی است.

```python
stock = {"BOOK":3, "PEN":5}
from langchain_core.tools import tool
@tool
def read_stock(sku: str) -> str:
    """Read inventory for one SKU."""
    value = stock.get(sku)
    return str(value) if value is not None else "not found"
assert read_stock.invoke({"sku":"BOOK"}) == "3"
```

### پیشنهاد مدل هنوز اجرا نیست

bind_tools قرارداد ابزار را به مدل معرفی می‌کند؛ invoke ممکن است صفر یا چند پیشنهاد برگرداند.

```python
if RUN_LIVE:
    try:
        from langchain_core.messages import HumanMessage, ToolMessage
        messages = [HumanMessage(content="Use the inventory tool to check BOOK stock.")]
        bound = model.bind_tools([read_stock])
        answer = bound.invoke(messages)
        print("Proposals:", answer.tool_calls)
        print("Stock unchanged:", stock["BOOK"])
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### اجرا و نتیجه

فقط نام مجاز و آرگومان قابل قبول را اجرا می‌کنیم. خروجی به شناسه درخواست متصل می‌شود. در این آزمایش تنها عملیات خواندنی داریم.

```python
if RUN_LIVE:
    try:
        messages.append(answer)
        for call in answer.tool_calls:
            if call["name"] != read_stock.name:
                raise ValueError("Unexpected tool")
            result = read_stock.invoke(call["args"])
            messages.append(ToolMessage(content=result, tool_call_id=call["id"]))
            print("Executed:", result, "ID:", call["id"])
        if answer.tool_calls:
            final = model.invoke(messages)
            print("Final:", final.content)
        else:
            print("No tool was called; task not verified")
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### تغییر state و ادعای موفقیت

فقط عملیات محلی در این مثال؛ مدل هیچ مجوز رزرو ندارد.

```python
def reserve_locally(sku, quantity, approved=False):
    if not approved or type(quantity) is not int or not 1 <= quantity <= stock.get(sku,0):
        return False
    stock[sku] -= quantity
    return True
claim = "Reserved one BOOK"
assert stock["BOOK"] == 3
assert not reserve_locally("BOOK",1)
assert reserve_locally("BOOK",1,approved=True)
assert stock["BOOK"] == 2
print("Actual approved local change:",stock)
```

## خودآزمایی
برای PEN درخواست بدهید؛ قبل از اجرای ابزار بررسی کنید مقدار محلی هنوز ۵ است. نتیجه و پیام نهایی را جدا مقایسه کنید.

**معیار پاسخ:** پیشنهاد به تنهایی شاهد نیست؛ نتیجه اجرای read_stock باید با داده محلی ۵ منطبق باشد.
