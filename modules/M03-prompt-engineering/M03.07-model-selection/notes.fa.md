# انتخاب مدل بر اساس کیفیت، هزینه و تأخیر

دو مدل در دسترس را با مسئله ثابت بسنجید و محدودیت ادعای benchmark را بشناسید.

## ترتیب انتخاب
ابتدا مسئله، قابلیت موردنیاز، محدودیت context و route را تعیین کنید. پس از آن دسترسی حساب، قیمت، نرخ، کیفیت روی داده خود، تأخیر و پایداری. نام مدل جدیدتر یا بزرگ‌تر معیار کافی نیست. برای تمرین، دو شناسه واقعی و قابل دسترس را خودتان در نوت‌بوک تعیین کنید.

## آزمایش کوچک واقعی
سه سؤال عددی کوتاه و مرجع مستقل داریم. هر دو مدل روی همان سؤال‌ها اجرا می‌شوند. مدت wall-clock شامل شبکه، صف و تولید است؛ TTFT یا tokens/s را اندازه نمی‌گیریم. سه مشاهده برای p95 پایدار کافی نیست؛ median را به عنوان توصیف همین اجرای کوچک گزارش می‌کنیم. تعداد نمونه، تنظیمات، تاریخ و مدل را ثبت کنید. کیفیت روی سه سؤال عددی درباره ترجمه یا coding نتیجه‌ای نمی‌دهد.

## هزینه و مثال دستی
اگر قیمت ورودی و خروجی به ازای یک میلیون توکن ۲ و ۸ واحد پول باشد، برای ۱۰۰۰ توکن ورودی و ۱۰۰ خروجی، هزینه پایه ۰٫۰۰۲۸ واحد است. این نرخ‌ها فرضی‌اند. تعرفه cache، reasoning، ابزار، تخفیف و مسیر سرویس ممکن است رابطه را تغییر دهند. اگر usage موجود نیست، هزینه را ناموجود ثبت کنید نه صفر.

## تصمیم مهندسی
| معیار | شاهد لازم |
|---|---|
| قابلیت | آزمایش route و قابلیت مدل |
| کیفیت | داده نماینده و مرجع |
| هزینه | usage واقعی و تعرفه |
| تأخیر | اندازه‌گیری با شرایط ثابت |
| پایداری | آزمون تکراری و نرخ خطا |

در صورت نبود گزینه واجد شرایط، نیازمندی یا بودجه را بازنگری کنید؛ fallback پنهان به ارائه‌دهنده دیگر مجاز نیست. در این درس هیچ قیمت یا نتیجه مدل از قبل اندازه‌گیری نشده است.

## راه‌اندازی آزمایش مستقل

در محیط Python 3.12 یا 3.13، SDK openai و python-dotenv را نصب کنید؛ برای M03.05، Pydantic v2 لازم است. نسخه‌های محیط M04 در ریپو ثبت شده‌اند. فایل .env خصوصی و RUN_LIVE=True فقط برای اجرای آگاهانه. حداکثر 6 درخواست در یک اجرای کامل؛ retry خودکار ندارد. وضعیت اجرای واقعی هنوز تأیید نشده.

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

### تعریف وظیفه و معیار

سه پرسش عددی با مرجع مستقل؛ این مجموعه کوچک برای تمرین است، نه معیار عمومی کیفیت.

```python
tasks = [("Return only the integer: 12+7", "19"),
         ("Return only the integer: 9*8", "72"),
         ("Return only the integer: 100-37", "63")]
from statistics import median
from time import perf_counter
MODEL_B = ""  # Set a second available model ID before live run.
```

### آزمایش واقعی دو مدل

هر مدل سه درخواست؛ مدل دوم باید صریحاً تعیین شود. زمان کل درخواست را می‌سنجیم، نه TTFT. هیچ عدد قیمت یا latency از قبل ساخته نشده.

```python
if RUN_LIVE:
    try:
        if not MODEL_B or MODEL_B == MODEL:
            raise ValueError("Choose a distinct model available in your account")
        measurements = []
        for model_id in (MODEL, MODEL_B):
            for question, reference in tasks:
                start = perf_counter()
                response = client.chat.completions.create(
                    model=model_id, messages=[{"role":"user","content":question}],
                    max_completion_tokens=40,
                )
                elapsed = perf_counter() - start
                choice = response.choices[0]
                answer = (choice.message.content or "").strip()
                usage = response.usage
                measurements.append({"model":model_id, "correct":choice.finish_reason=="stop" and answer==reference,
                    "seconds":elapsed, "input_tokens":usage.prompt_tokens if usage else None,
                    "output_tokens":usage.completion_tokens if usage else None})
        for model_id in (MODEL, MODEL_B):
            rows = [r for r in measurements if r["model"] == model_id]
            print(model_id, "accuracy:", sum(r["correct"] for r in rows)/len(rows),
                  "median wall time:", median(r["seconds"] for r in rows), rows)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### محاسبه هزینه پایه

قیمت‌های زیر فقط مثال ریاضی‌اند. قیمت واقعی از تعرفه همان مدل، تاریخ و مسیر به دست می‌آید.

```python
def estimate_cost(in_tokens, out_tokens, in_price, out_price):
    return (in_tokens * in_price + out_tokens * out_price) / 1_000_000
assert abs(estimate_cost(1000, 100, 2, 8) - .0028) < 1e-12
print("Hypothetical cost:", estimate_cost(1000,100,2,8))
```

### قید قابلیت قبل از رتبه‌بندی

قابلیت مورد نیاز مثل tool calling باید جداگانه تست شود. انتخاب را فقط بر اساس نام مدل انجام ندهید.

```python
required = {"text", "tools"}
capabilities = {"text"}  # illustrative contract, not model catalog
assert not required <= capabilities
print("Capability evidence required before selection")
```

## خودآزمایی

دو مدل واقعاً در دسترس را انتخاب کنید؛ اگر یکی قابلیت لازم را ندارد، صرفاً به دلیل هزینه کمتر آن را انتخاب نکنید.

**معیار پاسخ:** قابلیت شرط ورود است. کیفیت و هزینه باید با داده و تعرفه واقعی مقایسه شوند؛ بدون شاهد، انتخاب قطعی نکنید.
