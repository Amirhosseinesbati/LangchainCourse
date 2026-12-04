# شکستن مسئله و بررسی مستقل پاسخ

پاسخ مستقیم، نمونه‌گیری چندباره و استخراج همراه محاسبه را با یک مسئله قابل بررسی مقایسه کنید.

## ایده decomposition
یک مسئله چندمرحله‌ای را به استخراج داده، محاسبه و ساخت پاسخ تقسیم می‌کنیم. این کار زمانی مفید است که مرحله قطعی را بتوان دقیق‌تر با ابزار انجام داد. برای محاسبه ساده نیازی به چند ایجنت نداریم.

## مثال حل‌شده
۳ کتاب با قیمت ۸۰۰، ۱۰٪ تخفیف روی کتاب‌ها و ۵۰۰ هزینه ارسال. مبلغ اولیه ۲۴۰۰، تخفیف ۲۴۰، پس از تخفیف ۲۱۶۰ و مبلغ نهایی ۲۶۶۰ است. این مرجع مستقل از مدل محاسبه شده است. در این مثال گرد کردن مشکلی ایجاد نمی‌کند؛ در محاسبه پول عمومی سیاست گرد کردن باید صریح باشد.

## Self-consistency
به جای اعتماد به یک پاسخ، چند پاسخ تولید می‌کنیم و پرتکرارترین نتیجه را بررسی می‌کنیم. مقاله Self-Consistency در وظایف مشخص از تنوع مسیرهای استدلال استفاده کرده است؛ تکرار سه درخواست کوتاه در این درس فقط نمونه کوچکِ رأی‌گیری بر خروجی است و بازتولید مقاله نیست. در خطاهای همبسته، اکثریت می‌تواند غلط باشد. توضیح تولیدشده مدل را فرایند ذهنی واقعی آن ندانید.

## آزمایش واقعی
سه درخواست مستقیم و یک درخواست استخراج داریم. پاسخ ناقص یا غیرعددی را نامعتبر ثبت کنید. محاسبه با Python انجام می‌شود. اگر JSON استخراجی نادرست است، خطا را ثبت کنید؛ آن را با داده مرجع جایگزین نکنید. معیارها: صحت پاسخ، نرخ parse، تعداد درخواست و هزینه واقعی در صورت دسترسی.

| روش | فراخوانی در آزمایش | کنترل مستقل |
|---|---:|---|
| مستقیم | ۱ از سه پاسخ | مقایسه با مرجع |
| رأی‌گیری | ۳ | صحت نتیجه پرتکرار |
| استخراج و حساب | ۱ | کنترل فیلد و محاسبه |

## مرور
پیچیدگی افزوده تنها وقتی ارزش دارد که کیفیت یا قابلیت بررسی را بهتر کند. verifier محاسبه‌ای صحت استخراج را تضمین نمی‌کند. برای مسئله‌ای که تمام داده‌هایش از ابتدا ساختاریافته‌اند، تابع ساده Python انتخاب بهتری است.

## راه‌اندازی آزمایش مستقل

در محیط Python 3.12 یا 3.13، SDK openai و python-dotenv را نصب کنید؛ برای M03.05، Pydantic v2 لازم است. نسخه‌های محیط M04 در ریپو ثبت شده‌اند. فایل .env خصوصی و RUN_LIVE=True فقط برای اجرای آگاهانه. حداکثر 5 درخواست در یک اجرای کامل؛ retry خودکار ندارد. وضعیت اجرای واقعی هنوز تأیید نشده.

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

### مسئله قابل بررسی

قیمت را در واحد خرد پول می‌گیریم؛ محاسبه قطعی با Python انجام می‌شود.

```python
question = "3 books at 800 each, 10% discount on books, then 500 shipping. Return the final total as an integer."
subtotal = 3 * 800
expected = subtotal - subtotal * 10 // 100 + 500
print("Reference:", expected)
assert expected == 2660
```

### پاسخ مستقیم و نمونه‌گیری چندباره

سه درخواست از یک مدل؛ اولین پاسخ baseline مستقیم است. تنوع واقعی تضمین نمی‌شود. نتیجه پرتکرار را با reference مقایسه کنید.

```python
if RUN_LIVE:
    try:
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
        answers = []
        for _ in range(3):
            text, usage = ask([{"role": "user", "content": question}], limit=40)
            try:
                answers.append(int(text))
            except (TypeError, ValueError):
                answers.append(None)
        valid = Counter(x for x in answers if x is not None)
        winner = valid.most_common(2)
        vote = winner[0][0] if winner and (len(winner)==1 or winner[0][1]>winner[1][1]) else None
        print("Direct:", answers[0], "All:", answers, "Vote:", vote)
        print("Direct correct:", answers[0] == expected, "Vote correct:", vote == expected)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### تفکیک استخراج از حساب

دو درخواست دیگر برای استخراج و توضیح نتیجه می‌تواند لازم باشد، ولی این آزمایش فقط یک استخراج واقعی انجام می‌دهد؛ محاسبه محلی است.

```python
if RUN_LIVE:
    try:
        import json
        text, usage = ask([{"role":"user","content":question + " Instead of calculating, extract JSON only: quantity, price, discount_percent, shipping (integers)."}])
        if text is None:
            print("Extraction incomplete")
        else:
            fields = json.loads(text)
            keys = {"quantity", "price", "discount_percent", "shipping"}
            if set(fields) != keys or any(type(v) is not int or v < 0 for v in fields.values()) or not 0 <= fields["discount_percent"] <= 100:
                raise ValueError("Invalid fields")
            subtotal = fields["quantity"] * fields["price"]
            computed = subtotal - subtotal * fields["discount_percent"] // 100 + fields["shipping"]
            print(fields, computed, "correct:", computed == expected)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### چرا verifier تنها کافی نیست؟

اگر قیمت استخراجی ۷۰۰ باشد، حساب دقیق هم جواب غلط می‌دهد. خطای هر مرحله باید جدا قابل مشاهده باشد.

```python
incorrect_price = 700
wrong = 3 * incorrect_price - (3 * incorrect_price * 10 // 100) + 500
assert wrong != expected
print("Correct arithmetic on wrong data:", wrong)
```

## خودآزمایی

مسئله را با دو کتاب ۱۰۰۰ واحدی و حمل ۳۰۰ تغییر دهید؛ مرجع را محاسبه و نتیجه استخراج را بررسی کنید.

**معیار پاسخ:** ۱۸۰۰ + ۳۰۰ = ۲۱۰۰. اگر استخراج تعداد یا تخفیف غلط باشد، حساب درست نتیجه غلط می‌دهد.
