# از متن آزاد تا خروجی ساختاریافته

خروجی آزاد و schema-constrained را با درخواست واقعی مقایسه و قرارداد را محلی اعتبارسنجی کنید.

## چهار سطح اطمینان
متن آزاد ممکن است شامل Markdown باشد. JSON mode شکل JSON را هدف می‌گیرد. Structured Outputs در مدل و مسیر سازگار پاسخ را با schema محدود می‌کند. منطق دامنه و صحت معنایی هنوز بر عهده برنامه است. refusal، پایان ناقص و schema پشتیبانی‌نشده را موفقیت ندانید.

## مثال تیکت
category یکی از billing، technical، other و urgent دقیقاً Boolean است. هر دو لازم و فیلد اضافی ممنوع است. رشته "false" با مقدار Boolean false یکسان نیست؛ bool("false") در Python True می‌شود. به همین علت strict validation اهمیت دارد.

| ورودی | نحو JSON | Schema | معنا برای مشکل ورود |
|---|---|---|---|
| متن آزاد | خیر | خیر | نامشخص |
| urgent="false" | بله | خیر | نامعتبر |
| category=billing | بله | ممکن است بله | نادرست |
| category=technical, urgent=false | بله | بله | مطابق مرجع مثال |

## اجرای واقعی
با همان پیام، دو درخواست به مدل ارسال می‌کنیم؛ در درخواست دوم response_format با JSON Schema مشخص می‌شود. در Responses قرارداد متن ساختاریافته text.format است؛ آن را با Chat Completions مخلوط نکنید. هر دو پاسخ با Pydantic محلی بررسی می‌شوند. در این درس strict mode ویژگی route و مدل است؛ موفقیت schema محلی، پشتیبانی سرور را اثبات نمی‌کند.

## نکته تکمیلی
parser سخت‌گیر در کاربرد حساس ممکن است duplicate keys، حجم و nesting را جدا محدود کند؛ این موضوع در درس امنیت بررسی می‌شود. JSON Schema جای کنترل مجوز و موجودی واقعی را نمی‌گیرد. Tool Calling قالب درخواست یک عمل است، نه لزوماً خروجی نهایی.

## مرور
سه معیار جدا ثبت کنید: syntax/schema، correctness دسته، correctness فوریت. هیچ پاسخ ساختگی را برای اثبات constrained generation به کار نبرید.

## راه‌اندازی آزمایش مستقل

در محیط Python 3.12 یا 3.13، SDK openai و python-dotenv را نصب کنید؛ برای M03.05، Pydantic v2 لازم است. نسخه‌های محیط M04 در ریپو ثبت شده‌اند. فایل .env خصوصی را تنظیم کنید. اجرای سلول درخواست واقعی و هزینه‌دار ارسال می‌کند؛ Run All نیز هزینه دارد. حداکثر 2 درخواست در یک اجرای کامل؛ retry خودکار ندارد. وضعیت اجرای واقعی هنوز تأیید نشده.

```python
import os
MODEL = "gpt-4.1-mini"  # Check availability in your account.
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv(".env", override=False)
MODEL = os.getenv("AVALAI_MODEL", MODEL)
client = OpenAI(
    api_key=os.environ["AVALAI_API_KEY"],
    base_url="https://api.avalai.ir/v1",
    timeout=30, max_retries=0,
)
```

## پیاده‌سازی نمونه

### قرارداد Python

Pydantic واقعی نوع، enum و فیلد اضافی را بررسی می‌کند. این بخش بدون مدل اجرا می‌شود.

```python
from typing import Literal
from pydantic import BaseModel, ConfigDict, ValidationError
class Ticket(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    category: Literal["billing", "technical", "other"]
    urgent: bool
schema = Ticket.model_json_schema()
print(schema)
valid = Ticket.model_validate({"category": "technical", "urgent": False})
assert valid.urgent is False
```

### آزمایش خطا

JSON درست الزاماً با schema درست نیست.

```python
for raw in ['{"category":"other","urgent":"false"}',
            '{"category":"unknown","urgent":false}',
            '{"category":"other","urgent":false,"extra":1}']:
    try:
        Ticket.model_validate_json(raw)
    except ValidationError:
        print("Rejected:", raw)
    else:
        raise AssertionError("Invalid data accepted")
```

### دو درخواست واقعی

پرسش نمونه «رمز ورودم را فراموش کرده‌ام و فوری نیست» است. جزوه متن انگلیسی و نوت‌بوک متن فارسی همین تیکت را نشان می‌دهد. در هر آزمایش مدل و متن ثابت‌اند و فقط response_format عوض می‌شود. در صورت خطای سازگاری schema، پاسخ واقعی سرویس را ثبت کنید.

```python
instruction = (
    "Return a JSON object with category (billing, technical, other) "
    "and urgent (boolean)."
)
messages = [
    {"role": "system", "content": instruction},
    {"role": "user", "content": "I forgot my password. It is not urgent."},
]
expected_category, expected_urgent = "technical", False
for label, params in [
    ("unconstrained", {}),
    ("strict_schema", {"response_format": {"type":"json_schema","json_schema":{
        "name":"ticket", "strict":True, "schema":schema}}})
]:
    response = client.chat.completions.create(
        model=MODEL, messages=messages, max_completion_tokens=120, **params
    )
    choice = response.choices[0]
    if choice.finish_reason != "stop" or not choice.message.content:
        print(label, "incomplete/refused")
        continue
    try:
        record = Ticket.model_validate_json(choice.message.content)
        semantic_match = (
            record.category == expected_category
            and record.urgent is expected_urgent
        )
        print(label, record.model_dump(), "semantic match:", semantic_match)
    except ValidationError:
        print(label, "schema validation failed")
```

### ساختار و معنا

این شیء از نظر schema معتبر اما برای تیکت مشکل ورود غلط است.

```python
wrong = Ticket.model_validate({"category": "billing", "urgent": False})
assert wrong.category != "technical"
print("Valid schema, wrong meaning")
```

## خودآزمایی

یک تیکت پرداخت فوری را جایگزین سؤال کنید و معیار معنایی آن را پیش از اجرا تعیین کنید.

**معیار پاسخ:** billing و urgent=True در قرارداد آموزشی؛ پاسخ باید هم parse شود و هم با برچسب مرجع سازگار باشد.


## نکته تکمیلی برای مرور آزمایش

برای تیکت مشکل ورود، نمونهٔ زیر از نظر schema معتبر است، ولی برچسب آن اشتباه است.

```json
{"category":"billing","urgent":false}
```

 رشته "false" در strict bool رد می‌شود. در دو درخواست، متغیر اصلی response_format است؛ پشتیبانی schema از مدل/route باید واقعاً بررسی شود. اگر مسیر strict رد شود، نتیجه را محدودیت سازگاری بنامید نه شکست همه مدل‌ها.
