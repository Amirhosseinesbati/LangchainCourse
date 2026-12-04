# پیام‌ها و ورودی چندوجهی

نقش‌ها، content blocks، تاریخچه و یک آزمایش واقعی فهم تصویر را اجرا کنید.

## پیام، محتوا و metadata
SystemMessage سیاست برنامه را بیان می‌کند، HumanMessage داده و درخواست را، AIMessage خروجی مدل را و ToolMessage نتیجه ابزار را نگه می‌دارد. content ممکن است رشته یا فهرستی از اجزای متن و تصویر باشد. id پیام و tool_call_id دو شناسه متفاوت‌اند. usage_metadata ممکن است ناموجود باشد.

## تاریخچه از کجا می‌آید؟
در مثال نوت‌بوک، یک پاسخ واقعی دریافت می‌کنیم، همان AIMessage را به فهرست قبلی می‌افزاییم و پرسش دوم را ارسال می‌کنیم. این کار نمونه مدیریت تاریخچه در برنامه است و به معنی حافظه دائمی نیست. context با افزایش تاریخچه بزرگ می‌شود؛ حفظ پیام‌های خصوصی کاربر دیگر ممنوع است.

## ورودی تصویری واقعی
نمودار دو میله با Python و Pillow تولید می‌شود: میله آجری ارتفاع ۱۲۰ و میله آبی ارتفاع ۲۳۰ پیکسل دارد. پرسش کدام بلندتر است؛ مرجع blue است. تصویر در قالب PNG و content block مناسب ارسال می‌شود. نتیجه مدل باید از خود اجرا بیاید. این مثال فهم تصویر ساده را بررسی می‌کند، نه OCR یا کیفیت vision عمومی. پشتیبانی تصویر تابع مدل و route است؛ اگر مدل منتخب پشتیبانی نکرد، یک مدل سازگار انتخاب یا محدودیت را ثبت کنید.

| داده | شکل |
|---|---|
| متن | رشته یا text block |
| تصویر | image_url سازگار یا block استاندارد |
| پاسخ | AIMessage |
| نتیجه ابزار | ToolMessage با call id |

## مرور
یک پیام تصویری به تنهایی دلیل پشتیبانی مدل نیست. جدا بودن نقش‌ها نیز امنیت کامل ایجاد نمی‌کند. در درس M05 پیوند بین tool_calls و نتیجه واقعی را بررسی خواهیم کرد. درس حافظه M09 به مدیریت طول و persistence می‌پردازد.

## اجرای آزمایش

محیط SDK M04 را نصب کنید. فایل .env خصوصی و RUN_LIVE=True فقط هنگام اجرای آگاهانه؛ از چاپ کلید یا trace خودداری کنید. مسیر مدل در این درس Chat Completions است. دسترسی مدل/route تأیید نشده.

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

### ساخت پیام‌ها

اشیای واقعی LangChain، content و role را از هم جدا می‌کنند.

```python
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
system = SystemMessage(content="Answer briefly.")
human = HumanMessage(content="Explain RAG.")
print(system.type, human.type)
assert system.type == "system" and human.type == "human"
```

### گفت‌وگو با تاریخچه واقعی

دو درخواست؛ پاسخ اول را به عنوان AIMessage واقعی به تاریخچه اضافه کنید.

```python
if RUN_LIVE:
    try:
        messages = [system, human]
        answer = model.invoke(messages)
        print(answer.content, answer.usage_metadata)
        messages += [answer, HumanMessage(content="Give one practical example.")]
        followup = model.invoke(messages)
        print(followup.content)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### Content block و تصویر محلی

در این نمونه تصویر واقعی دو میله رنگی تولید می‌شود. پاسخ مرجع از طول میله‌ها معلوم است. برای بخش تصویر Pillow نصب کنید و مدل vision سازگار انتخاب کنید.

```python
if RUN_LIVE:
    try:
        from PIL import Image, ImageDraw
        from io import BytesIO
        import base64
        image = Image.new("RGB", (480, 320), "white")
        draw = ImageDraw.Draw(image)
        draw.rectangle((100, 160, 190, 280), fill="#B44C42")
        draw.rectangle((280, 50, 370, 280), fill="#2949AC")
        display(image)
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        data_url = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
        message = HumanMessage(content=[
            {"type":"text","text":"Which bar is taller, red or blue? Answer one color."},
            {"type":"image_url","image_url":{"url":data_url}},
        ])
        vision_answer = model.invoke([message])
        print("Answer:", vision_answer.content, "| Reference: blue")
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### ارتباط شناسه ابزار

نمونه محلی صرفاً ساختار پیام است، نه خروجی واقعی مدل. اجرای ابزار در M05.

```python
call_id = "example-1"
result = ToolMessage(content="3", tool_call_id=call_id)
assert result.tool_call_id == call_id
print(result.type, result.tool_call_id, result.content)
```

## خودآزمایی
ارتفاع دو میله را در تصویر عوض کنید و پیش از فراخوانی مرجع را تعیین کنید؛ نتیجه واقعی را بررسی کنید.

**معیار پاسخ:** مرجع مستقل از مدل باید از مختصات رسم به دست آید. پاسخ مدل ممکن است غلط باشد.
