# یادگیری در زمینه؛ از Zero-shot تا Few-shot

سه روش پرامپت را روی یک holdout ثابت با مدل واقعی مقایسه کنید.

## سه شیوه در یک نگاه
Zero-shot از دستور بدون demonstration استفاده می‌کند. Few-shot نمونه ورودی و خروجی را در context قرار می‌دهد؛ وزن‌های مدل تغییر نمی‌کنند. Dynamic few-shot مثال‌ها را بر اساس پرسش از بانک نمونه انتخاب می‌کند. این انتخاب می‌تواند قواعد ساده یا بازیابی معنایی داشته باشد؛ روش معنایی در M06–M07 بررسی می‌شود.

| روش | نمونه در پرامپت | نکته |
|---|---|---|
| Zero-shot | صفر | ساده و کم‌هزینه‌تر از نظر ورودی |
| Few-shot | سه مثال ثابت | نشان دادن قرارداد دسته‌بندی |
| Dynamic | دو مثال مرتبط | انتخاب و پوشش مثال اهمیت دارد |

## طراحی آزمایش
سه نمونه demo و چهار نمونه holdout نوت‌بوک را ببینید. متن یکسان، مدل یکسان، سقف خروجی یکسان؛ راهبرد demonstration تغییر می‌کند؛ تعداد مثال در Few-shot و Dynamic نیز متفاوت است. معیار accuracy تعداد پاسخ درست تقسیم بر کل است؛ پاسخ نامعتبر یا ناقص هم در مخرج می‌ماند. اگر روش B سه پاسخ صحیح و روش A دو پاسخ صحیح داشته باشد، اختلاف ۲۵ واحد درصد است، ولی فقط یک نمونه تفاوت دارد؛ از آن نتیجه کلی نگیرید. این عدد صرفاً مثال حسابی است، نه نتیجه مدل.

## نمونه کنترل‌شده
baseline کلیدواژه‌ای واقعی روی چهار رکورد، سه مورد درست می‌دهد؛ تراکنش برگشت خورد را اشتباه می‌گیرد. مدل ممکن است بهتر یا بدتر باشد. در آزمایش واقعی، متن ورودی، برچسب مرجع، پاسخ، correctness و usage هر مورد ثبت می‌شود. نمودارهای مدل را فقط بعد از اجرای واقعی رسم کنید.

## خطر نشت و سوگیری
اگر holdout در demonstration قرار بگیرد، ارزیابی به شدت خوش‌بینانه می‌شود. برای طراحی از demo/train، برای تنظیم از dev و برای ارزیابی نهایی از test جدا استفاده کنید. مثال بیشتر همیشه بهتر نیست؛ ترتیب، تنوع، طول context و هزینه را بسنجید.

## خودآزمایی
اگر نمونه‌های train و test مشابه اما یکسان نباشند، هنوز احتمال leakage معنایی وجود دارد. اگر مدل روی چهار نمونه ۱۰۰٪ شد، آیا برای انتشار آماده است؟ خیر؛ نیاز به مجموعه نماینده و سنجش دسته‌های نادر داریم.

## راه‌اندازی آزمایش مستقل

در محیط Python 3.12 یا 3.13، SDK openai و python-dotenv را نصب کنید؛ برای M03.05، Pydantic v2 لازم است. نسخه‌های محیط M04 در ریپو ثبت شده‌اند. فایل .env خصوصی را تنظیم کنید. اجرای سلول درخواست واقعی و هزینه‌دار ارسال می‌کند؛ Run All نیز هزینه دارد. حداکثر 12 درخواست در یک اجرای کامل؛ retry خودکار ندارد. وضعیت اجرای واقعی هنوز تأیید نشده.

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

### داده و مثال‌های آموزشی

مثال‌ها برای طراحی پرامپت‌اند، holdout برای مقایسه. این چهار نمونه فقط تمرین آموزشی هستند.

```python
demo = [("پرداخت ناموفق", "billing"),
        ("رمز ورود کار نمی‌کند", "technical"),
        ("ساعت کاری فروشگاه", "other")]
holdout = [("هزینه ارسال", "billing"),
           ("خطا هنگام ورود", "technical"),
           ("آدرس شعبه", "other"),
           ("تراکنش برگشت خورد", "billing")]
assert not ({x for x,_ in demo} & {x for x,_ in holdout})
```

### ساخت سه نوع پرامپت

در zero-shot مثال نداریم؛ در few-shot سه مثال ثابت داریم؛ در dynamic دو نمونه از demo با اشتراک واژه انتخاب می‌کنیم.

```python
def build_prompt(ticket, examples=()):
    instruction = (
        "Classify as billing, technical, or other. "
        "Output only the label."
    )
    messages = [{"role": "system", "content": instruction}]
    for text, label in examples:
        messages += [{"role": "user", "content": text},
                     {"role": "assistant", "content": label}]
    return messages + [{"role": "user", "content": ticket}]
def select_examples(query):
    words = set(query.split())
    return sorted(demo, key=lambda row: -len(words & set(row[0].split())))[:2]
print(build_prompt(holdout[0][0], demo))
print(select_examples("رمز ورود جدید"))
```

### مقایسه واقعی و نتیجه قابل مشاهده

سه روش × چهار رکورد = ۱۲ درخواست. اگر بودجه کافی ندارید فقط زیرمجموعه‌ای ثابت از هر سه روش را اجرا کنید. هیچ عدد از قبل ساخته نشده است.

```python
def ask(messages, limit=120):
    response = client.chat.completions.create(
        model=MODEL, messages=messages,
        max_completion_tokens=limit,
    )
    choice = response.choices[0]
    if choice.finish_reason != "stop" or not choice.message.content:
        return None, response.usage
    return choice.message.content.strip(), response.usage
results = []
for method in ["zero", "few", "dynamic"]:
    for ticket, truth in holdout:
        examples = () if method == "zero" else demo if method == "few" else select_examples(ticket)
        label, usage = ask(build_prompt(ticket, examples), limit=30)
        results.append({"method": method, "ticket": ticket, "truth": truth,
                        "answer": label, "correct": label == truth,
                        "tokens": usage.total_tokens if usage else None})
for method in ["zero", "few", "dynamic"]:
    rows = [r for r in results if r["method"] == method]
    print(method, sum(r["correct"] for r in rows) / len(rows), rows)
```

### مقایسه با baseline واقعی غیرمدلی

این محاسبه قطعی روی همان چهار رکورد است و هزینه API ندارد.

```python
def keyword_baseline(text):
    if any(w in text for w in ["پرداخت", "فاکتور", "هزینه"]): return "billing"
    if any(w in text for w in ["رمز", "خطا", "ورود"]): return "technical"
    return "other"
baseline = sum(keyword_baseline(x) == y for x,y in holdout) / len(holdout)
print("Keyword baseline:", baseline)
assert baseline == .75
```

## خودآزمایی

یک مثال مرزی جدید فقط به demo اضافه کنید. آزمایش را با همان چهار holdout و بودجه قبلی تکرار کنید؛ نتیجه واقعی را جدا گزارش کنید.

**معیار پاسخ:** داده holdout نباید به بانک مثال افزوده شود. مقایسه باید paired و با مدل ثابت انجام شود.


## نکته تکمیلی برای مرور آزمایش

در آزمایش فعلی Few-shot سه مثال ثابت و Dynamic دو مثال دارد، بنابراین علاوه بر روش انتخاب، تعداد مثال نیز تغییر می‌کند. این مقایسه سه راهبرد است و اثر خالص انتخاب پویا را جدا نمی‌کند. برای ablation اختیاری تعداد مثال‌های دو روش را برابر کنید و tie-break و ترتیب را ثابت نگه دارید. انتخاب واژگانی در نوت‌بوک ساده است و ممکن است هم‌پوشانی صفر داشته باشد؛ retrieval معنایی در M06–07.
