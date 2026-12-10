# ارزیابی و نسخه‌بندی پرامپت

دو پرامپت واقعی را روی داده ثابت مقایسه و خطاها و شواهد را ثبت کنید.

## هدف و معیار
پرامپت خوب بدون تعریف وظیفه معنا ندارد. برای classifier، تعریف دسته، برچسب مرجع و خطای هزینه‌بر مهم است. برای خروجی باز، rubric و داوری انسانی لازم می‌شود؛ مدل داور نیز نیاز به کالیبراسیون دارد.

## چرخه آزمایش
داده demo/train برای طراحی، dev برای انتخاب و test/holdout برای سنجش نهایی است. در آزمایش دو نسخه نوت‌بوک، مدل و چهار ورودی ثابت‌اند و فقط دستور دسته‌بندی تغییر می‌کند. برای هر پاسخ، صحت و نامعتبر بودن را ثبت می‌کنیم. اگر سرویس خطا بدهد، آن را جدا گزارش می‌کنیم؛ نه اینکه از مخرج حذف کنیم و accuracy را بالا ببریم. fingerprint هش متن پرامپت است، نه دلیل صحت یا محافظ داده حساس.

## مثال حسابی و confusion matrix
اگر از چهار پاسخ، سه مورد صحیح و یکی نامعتبر باشد، accuracy=0.75 است. اگر نسخه دیگر دو پاسخ صحیح داشته باشد، اختلاف ۲۵ واحد درصد فقط یک نمونه است. Confusion matrix سطر حقیقت و ستون پیش‌بینی را نگه می‌دارد. نامعتبر دسته مستقل است. این مثال عددی تعریف معیار است، نه اندازه‌گیری مدل.

| رخداد | برخورد |
|---|---|
| برچسب درست | صحیح |
| برچسب مجاز ولی غلط | غلط |
| پاسخ نامعتبر یا ناقص | غلط / دسته جدا |
| خرابی transport | اجرای آزمایش ناموفق؛ گزارش جدا |

## تمرین واقعی
در نوت‌بوک هر دو نسخه را اجرا کنید و تغییر پاسخ هر مورد را کنار برچسب مرجع ببینید. بهبود کلی ممکن است خطای یک دسته نادر را پنهان کند. برای تصمیم واقعی داده بیشتر و نماینده، تکرار و فاصله اطمینان لازم است؛ در M16 توسعه می‌دهیم.

## راه‌اندازی آزمایش مستقل

در محیط Python 3.12 یا 3.13، SDK openai و python-dotenv را نصب کنید؛ برای M03.05، Pydantic v2 لازم است. نسخه‌های محیط M04 در ریپو ثبت شده‌اند. فایل .env خصوصی را تنظیم کنید. اجرای سلول درخواست واقعی و هزینه‌دار ارسال می‌کند؛ Run All نیز هزینه دارد. حداکثر 8 درخواست در یک اجرای کامل؛ retry خودکار ندارد. وضعیت اجرای واقعی هنوز تأیید نشده.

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

### مجموعه ارزیابی و دو نسخه

داده کوچک مصنوعی، برچسب مستقل و دستورهای متفاوت. هدف یادگیری روش paired comparison است.

```python
dataset = [("پرداخت ناموفق", "billing"),
           ("رمز ورود", "technical"),
           ("آدرس فروشگاه", "other"),
           ("تراکنش برگشت خورد", "billing")]
prompts = {
    "v1": "Classify as billing, technical, or other. Output only the label.",
    "v2": "Classify: billing means payment/refund/fees; technical means login/software errors; other means general information. Output only the label."
}
import hashlib
for name, prompt in prompts.items():
    print(name, hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:12])
```

### معیار قابل محاسبه

تعداد صحیح تقسیم بر کل؛ missing در مخرج می‌ماند. این مثال محاسبه معیار است، نه benchmark مدل.

```python
def accuracy(expected, predicted):
    if not expected or len(expected) != len(predicted):
        raise ValueError("length mismatch")
    return sum(a == b for a,b in zip(expected,predicted)) / len(expected)
assert accuracy(["billing", "other"], ["billing", None]) == .5
```

### اجرای دو نسخه روی همان داده

۸ درخواست واقعی، بدون retry. نتایج از خود مدل به دست می‌آیند؛ نامعتبر را به None تبدیل می‌کنیم.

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
from collections import Counter
truth = [label for _,label in dataset]
experiment = None
predictions = {}
for name, prompt in prompts.items():
    predicted = []
    for text, label in dataset:
        answer, usage = ask([
            {"role": "system", "content": prompt},
            {"role": "user", "content": text},
        ], limit=30)
        predicted.append(
            answer if answer in {"billing", "technical", "other"}
            else None
        )
        print(name, text, label, predicted[-1], "usage:", usage)
    predictions[name] = predicted
    print(name, "accuracy", accuracy(truth,predicted))
    print("Confusion:", Counter(zip(truth,predicted)))
for i,(before,after) in enumerate(zip(predictions["v1"],predictions["v2"])):
    if before != after:
        print("Changed", dataset[i], before, after)

from hashlib import sha256
experiment = {
    "dataset": "ticket-toy-v1",
    "model": MODEL,
    "status": "executed",
    "scores": {name: accuracy(truth, values)
               for name, values in predictions.items()},
    "prompt_sha256": {name: sha256(prompt.encode("utf-8")).hexdigest()
                      for name, prompt in prompts.items()},
}
```

### گزارش و شرط پذیرش

از داده کوچک نتیجه قطعی نگیرید. نام مدل، نسخه prompt، شناسه داده و وضعیت live را ثبت کنید.

```python
if globals().get("experiment") is None:
    print("Comparison not completed. Run both prompt versions first.")
else:
    print(experiment)
```

## خودآزمایی

پیش از اجرای مجدد، یک شرط پذیرش تعیین کنید و گزارش کنید که کدام مورد بهتر یا بدتر شده است.

**معیار پاسخ:** معیار باید قبل از مشاهده test تعیین شود؛ یک accuracy یکسان الزاماً الگوی خطای یکسان ندارد.


## نکته تکمیلی برای مرور آزمایش

چهار نمونه برای آموزش روش‌اند. اگر یک نسخه ۳/۴ و دیگری ۲/۴ درست دارد، اختلاف ۲۵ واحد درصد فقط یک رکورد است. هش پرامپت نسخه را شناسایی می‌کند، نه model version یا حفظ حریم خصوصی. سلول گزارش executed فقط پس از تکمیل آزمایش اجرا شود؛ اجرای آن به تنهایی شاهد مدل نیست. اگر transport قطع شد گزارش ناقص را از benchmark کامل جدا کنید.
