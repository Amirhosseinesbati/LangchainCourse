# M04.07 — Streaming، Async، Batch، Retry و Fallback

هدف: قطعه‌های stream را مشاهده کنید و retry و fallback محدود با callback بدون شبکه اجرا کنید.

## Streaming
stream لزوماً token-level نیست؛ برخی مرحله‌ها buffer می‌کنند. RunnableGenerator می‌تواند قطعه‌های iterator را منتقل کند. برای متن، chunks را ترکیب کنید؛ برای JSON و tool calls ابتدا خروجی کامل و معتبر را بررسی کنید. پاسخ نیمه‌کاره نباید عمل حساس ایجاد کند. در UI پایان، خطا و cancellation را تفکیک کنید.

## Async و batch
ainvoke با event loop سازگار است؛ blocking code ممکن است با thread اجرا شود. batch ممکن است چند درخواست همزمان ایجاد کند. محدودیت نرخ، max_concurrency، timeout کل و budget مستقل‌اند. از اجرای batch زنده بدون بودجه صریح خودداری کنید.

## Retry
with_retry روی جزء مستعد خطای موقت اعمال شود، نه کل pipeline دارای side effect. نمونه TimeoutError یک بار شکست و بار دوم موفق می‌شود؛ سقف دو تلاش و بدون jitter صرفاً برای تست قطعی است. در تولید backoff، deadline و سیاست idempotency لازم است. timeout ممکن است بعد از مصرف اعتبار باشد.

## Fallback
with_fallbacks پس از exception مجاز مسیر جایگزین را اجرا می‌کند. در مثال fallback محلی و صریح است، نه ارائه‌دهنده پولی دیگر. fallback برای خطای validation یا مجوز باید تعریف جدا داشته باشد. نتیجه جایگزین را به کاربر و ارزیابی برچسب بزنید. هیچ fallback پنهانی به provider دیگر مجاز نیست.

## Callback
callback رخدادهای اجرا را مشاهده می‌کند و برای log و metric مفید است. مثال تعداد پایان chain را ثبت می‌کند. trace کامل ممکن است محتوای خصوصی داشته باشد؛ LangSmith پیش‌فرض خاموش است. callback موفقیت فنی را نشان می‌دهد، نه درستی پاسخ مدل.

## منابع
- https://reference.langchain.com/python/langchain-core/runnables/base/Runnable
- https://reference.langchain.com/python/langchain-core/runnables/retry
- https://reference.langchain.com/python/langchain-core/runnables/fallbacks

## streaming واقعی مدل

در نوت‌بوک علاوه بر generator محلی، یک درخواست stream به مدل واقعی ارسال می‌شود. chunk.content را به صورت تدریجی نمایش دهید؛ همه chunkها الزاماً یک توکن یا متن ساده نیستند. خروجی نهایی را پس از پایان بررسی کنید. سپس ainvoke و batch روی دو سؤال کوتاه اجرا می‌شوند؛ مجموع چهار درخواست در یک اجرای کامل. از latency این چهار نمونه benchmark نتیجه نگیرید.

```python
for chunk in model.stream("Explain RAG briefly."):
    print(chunk.content, end="", flush=True)
```

در تست retry عمداً یک TimeoutError محلی ایجاد می‌کنیم؛ این شکست مصنوعی هدف آموزشی دارد: سیاست تکرار بدون مصرف هزینه سرویس. برای fallback نیز تابع محلی صریح است. در اجرای واقعی retry پیش‌فرض صفر و fallback خودکار به سرویس دیگر غیرفعال است.

## مرور
Streaming شکل تحویل را تغییر می‌دهد؛ async شکل انتظار؛ batch مجموعه ورودی‌ها؛ retry سیاست تکرار؛ fallback مسیر جایگزین. هرکدام مسئله متفاوتی دارند. هزینه و نرخ سرویس را مستقل بررسی کنید.


## پنج مسئله متفاوت
| نیاز | API | شاهد |
|---|---|---|
| نمایش تدریجی | stream | قطعه‌ها و پایان |
| انتظار غیرمسدودکننده | ainvoke | await نتیجه |
| چند ورودی | batch/abatch | نتیجه هر ورودی |
| خطای موقت | with_retry | شمار تلاش |
| جایگزین صریح | with_fallbacks | مسیر واقعی |

در نوت‌بوک RunnableGenerator متن ABC را به A، B، C می‌شکند؛ این generator واقعی محلی است، نه توکن مدل. stream مدل واقعی در بخش API جداست. جمع رشته‌ها لزوماً برای JSON و tool_call کافی نیست.

تابع flaky بار اول TimeoutError و بار دوم recovered می‌دهد. with_retry فقط همان exception را با سقف دو تلاش تکرار می‌کند. ValueError تکرار نمی‌شود. تعداد رخدادهای on_chain_end می‌تواند به ساختار فراخوانی داخلی بستگی داشته باشد؛ آن را تعداد درخواست مدل ندانید.

خودآزمایی: آیا max_concurrency=2 تضمین می‌کند rate limit رخ ندهد؟ خیر، نرخ در بازه زمانی مستقل است. آیا timeout ثابت می‌کند عملیات نوشتن رخ نداده؟ خیر. اجرای زنده درس چهار درخواست (یک stream، یک ainvoke، دو batch) دارد. latency و کیفیت هنوز اندازه‌گیری نشده‌اند.
