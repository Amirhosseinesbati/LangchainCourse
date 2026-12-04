# ارتباط مستقیم با مدل؛ دو مسیر API

درخواست واقعی متن را با SDK مستقیم بسازید و تفاوت قرارداد Chat Completions و Responses را ببینید.

## چرا قبل از Framework با API کار می‌کنیم؟
کتابخانه سطح بالاتر قراردادی را پنهان می‌کند که برای اشکال‌زدایی باید بشناسیم. درخواست از برنامه به SDK، سپس سرویس مقصد و مدل می‌رود. پاسخ می‌تواند متن، tool call یا وضعیت ناقص باشد. موفقیت اتصال تنها یکی از معیارهاست.

## دو شکل درخواست
| ویژگی | Chat Completions | Responses |
|---|---|---|
| ورودی | messages | input و instructions |
| خروجی متن | choices[0].message.content | output_text |
| وضعیت | finish_reason | status و incomplete_details |
| سقف خروجی | max_completion_tokens | max_output_tokens |

راهنمای فعلی ارائه‌دهنده، Responses را برای جریان‌های جدیدِ سازگار توصیه می‌کند. مسیر Chat برای فهم نقش پیام‌ها و سازگاری درس‌های بعد حفظ شده است؛ این توصیه به معنی پشتیبانی همه مدل‌ها از هر دو مسیر نیست.

## اجرای واقعی و خطا
هر دو درخواست در نوت‌بوک وجود دارند. قبل از اجرا کلید خصوصی و شناسه مدل سازگار را تنظیم کنید. 401/403 به دسترسی، 429 به محدودیت یا اعتبار و timeout به شبکه یا زمان انتظار مربوط می‌شود؛ علت دقیق را از وضعیت حساب و پیام امن خطا بررسی کنید. HTTP 200 با پاسخ ناقص معادل نتیجه قابل استفاده نیست. هیچ پاسخ ساختگی را به جای خروجی زنده گزارش نکنید.

## تمرین و مرور
همان سؤال را در دو مسیر اجرا کنید. در صورت دسترسی، متن، وضعیت پایان و usage را مقایسه کنید. تفاوت شکل داده الزاماً تفاوت کیفیت نیست. اگر یک مسیر رد شد، آن را به عنوان محدودیت سازگاری ثبت کنید. چرا سقف توکن معادل سقف هزینه نیست؟ چون ورودی، تعرفه، عملیات اضافی و تلاش‌های مجدد هم ممکن است هزینه داشته باشند.

## راه‌اندازی آزمایش مستقل

در محیط Python 3.12 یا 3.13، SDK openai و python-dotenv را نصب کنید؛ برای M03.05، Pydantic v2 لازم است. نسخه‌های محیط M04 در ریپو ثبت شده‌اند. فایل .env خصوصی و RUN_LIVE=True فقط برای اجرای آگاهانه. حداکثر 2 درخواست در یک اجرای کامل؛ retry خودکار ندارد. وضعیت اجرای واقعی هنوز تأیید نشده.

```python
import os
RUN_LIVE = False  # Enable only for a paid lab
MODEL = "gpt-4.1-mini"  # Check availability in your account.
if RUN_LIVE:
    from dotenv import load_dotenv
    from openai import OpenAI
    load_dotenv(".env", override=False)
    MODEL = os.getenv("AVALAI_MODEL", MODEL)
    client = OpenAI(
        api_key=os.environ["AVALAI_API_KEY"],
        base_url="https://api.avalai.ir/v1",
        timeout=30, max_retries=0,
    )
else:
    print("LIVE NOT RUN — no model response generated.")
```

## پیاده‌سازی نمونه

### پیام و مقصد

یک سؤال کوتاه و عمومی به مدل می‌دهیم. model شناسه مدل است، messages تاریخچه پیام و کلید فقط برای دسترسی است.

```python
messages = [
    {"role": "system", "content": "Answer in one concise sentence."},
    {"role": "user", "content": "What is retrieval-augmented generation?"},
]
print(messages)
```

### Chat Completions — درخواست واقعی

در صورت فعال‌سازی، دقیقاً یک درخواست به مقصد تنظیم‌شده ارسال می‌شود. finish_reason طول یا tool call را از تکمیل متن جدا می‌کند.

```python
if RUN_LIVE:
    try:
        chat = client.chat.completions.create(
            model=MODEL, messages=messages, max_completion_tokens=120
        )
        choice = chat.choices[0]
        print("Finish:", choice.finish_reason)
        if choice.finish_reason == "stop" and choice.message.content:
            print(choice.message.content)
            print("Usage:", chat.usage)
        else:
            print("No complete text answer")
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### Responses — همان سؤال، قرارداد متفاوت

این مسیر برای کاربرد جدید در صورت پشتیبانی مدل توصیه شده است؛ سازگاری را جدا بررسی کنید. دستور در instructions و ورودی در input قرار دارد.

```python
if RUN_LIVE:
    try:
        result = client.responses.create(
            model=MODEL,
            instructions=messages[0]["content"],
            input=messages[1]["content"],
            max_output_tokens=120,
        )
        print("Status:", result.status)
        if result.status == "completed" and result.output_text:
            print(result.output_text)
            print("Usage:", result.usage)
        else:
            print("No completed text:", result.incomplete_details)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### بررسی قرارداد بدون شبکه

نمونه کوچک زیر فقط رفتار برنامه در برابر پایان ناقص را می‌آزماید؛ پاسخ مدل نیست.

```python
def complete_text(finish_reason, content):
    return content if finish_reason == "stop" and content else None
assert complete_text("length", "partial") is None
assert complete_text("stop", "example") == "example"
```

## خودآزمایی

تفاوت ساخت شیء client، ارسال درخواست و دریافت پاسخ کامل را توضیح دهید. یکی از دو سؤال را با فارسی جایگزین کنید؛ تعداد درخواست را افزایش ندهید.

**معیار پاسخ:** client صرفاً رابط است؛ create درخواست می‌فرستد؛ وضعیت پایان و محتوا تعیین می‌کنند پاسخ کامل و قابل استفاده است یا خیر.
