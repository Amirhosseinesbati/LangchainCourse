# M04.05 — Runnable Interface

هدف: invoke، batch و ainvoke را با یک تابع قطعی مقایسه و قرارداد ورودی و خروجی را تشریح کنید.

## abstraction
Runnable واحدی با قرارداد invoke است. RunnableLambda یک تابع را در این قرارداد می‌پیچد. invoke یک ورودی، batch چند ورودی، ainvoke اجرای awaitable و stream قطعه‌های خروجی را هدف می‌گیرد. پیش‌فرض batch ممکن است thread pool باشد؛ به معنی درخواست batch واقعی provider نیست. async نیز همیشه I/O native نیست. پیش‌فرض stream ممکن است یک خروجی نهایی بدهد؛ نوع component تعیین‌کننده است.

## ترکیب ریاضی
f(x)=x+1 و g(x)=2x؛ g∘f(3)=8. در LCEL عبارت f | g خروجی f را به g می‌فرستد. ترتیب مهم است؛ f∘g(3)=7. نوع خروجی هر مرحله باید با ورودی مرحله بعد سازگار باشد. برای [1,2,3] خروجی [4,6,8]. این تست deterministic است و هزینه یا سرعت مدل واقعی را اندازه نمی‌گیرد.

## Config
RunnableConfig شامل tags، metadata، callbacks و max_concurrency است. config اجرایی را از داده تجاری جدا نگه دارید. max_concurrency محدودیت فعال بودن کار در برخی مسیرهاست؛ جای rate limiter provider یا بودجه کل نیست. از داده حساس در tags و metadata اجتناب کنید.

## Schema و مشاهده
get_input_schema/get_output_schema می‌توانند اطلاعات ساختاری بدهند، اما type inference برای lambda بدون annotation کامل نیست. type/schema اعلامی الزاماً validation runtime نیست؛ تست و validation مستقل لازم است.

## منابع
- https://reference.langchain.com/python/langchain-core/runnables/base/Runnable
- https://reference.langchain.com/python/langchain-core/runnables/base/RunnableLambda

## مثال حل‌شده و اجرای قابل تکرار

فرض کنید دو تابع f(x)=x+1 و g(x)=2x داریم. برای ورودی ۳، ابتدا f(3)=4 و سپس g(4)=8. در ترتیب معکوس، g(3)=6 و f(6)=7. بنابراین عملگر ترکیب فقط تزئین سینتکس نیست؛ مسیر داده را مشخص می‌کند.

```python
from langchain_core.runnables import RunnableLambda

f = RunnableLambda(lambda x: x + 1)
g = RunnableLambda(lambda x: x * 2)
chain = f | g
print(chain.invoke(3))
print(chain.batch([1, 2, 3]))
print((g | f).invoke(3))
```

خروجی قطعی ۸، فهرست [۴،۶،۸] و ۷ است. در این مثال مدل زبانی و شبکه وجود ندارند، اما Runnable واقعی کتابخانه اجرا می‌شود. این یک محاسبه واقعی است، نه پاسخ جعلی مدل.

## جدول مرور رابط‌ها

| رابط | ورودی | خروجی |
|---|---|---|
| invoke | یک ورودی | نتیجه |
| batch | فهرست ورودی‌ها | فهرست نتایج |
| ainvoke | یک ورودی | نتیجه awaitable |
| stream | یک ورودی | iterator قطعه‌های خروجی |

در Jupyter از await chain.ainvoke(4) استفاده کنید؛ انتظار ۱۰ است. در برنامه معمول Python آن را در coroutine اجرا کنید. جریان stream بسته به اجزای chain ممکن است فقط نتیجه نهایی بدهد؛ همیشه توکن‌به‌توکن نیست.

## اشتباه رایج: ناسازگاری قرارداد

اگر تابع اول dict برگرداند و تابع دوم رشته بخواهد، صرف استفاده از Runnable مشکل را حل نمی‌کند. پیش از ترکیب نوع داده را بررسی کنید. از type hint به عنوان راهنمای قرارداد بهره بگیرید؛ آن را validator خودکار همه داده‌ها ندانید.

## خودآزمایی

۱. چرا batch معادل یک درخواست HTTP واحد نیست؟ پاسخ: اجرای پیش‌فرض می‌تواند چند invoke باشد؛ batching واقعی سرویس قرارداد جداگانه دارد.

۲. اگر مربع و سپس جمع با ۳ را ترکیب کنیم، برای [۰،۲،۳] چه نتیجه‌ای داریم؟ پاسخ: [۳،۷،۱۲]. نوت‌بوک مستقل درس همین تمرین را با SDK اجرا می‌کند.

۳. آیا برای یک جمع ساده باید Runnable بسازیم؟ پاسخ: خیر؛ وقتی به رابط مشترک ترکیب و مشاهده اجرا نیاز داریم مفید است. از پیچیدگی بی‌دلیل بپرهیزید.

## چرا کلاس جدا نمی‌سازیم؟

تعریف RunnableLambda روی دو تابع کوچک برای فهم interface کافی است. ساخت کلاس MiniRunnable در این مرحله فقط بازسازی انتزاع کتابخانه است؛ حذف شد تا دانشجو مستقیم رفتار SDK را ببیند. در صورت علاقه به طراحی framework می‌توان آن را بعداً تمرین اختیاری کرد. callback و schema در بخش تکمیلی قرار می‌گیرند؛ برای نخستین invoke لازم نیستند.


## نکته تکمیلی برای مرور

در x=3، g(f(x))=8 و f(g(x))=7. batch برای [1,2,3,4] خروجی [4,6,8,10] دارد؛ ainvoke(4)=10. در مثال return_exceptions، خطای یک ورودی در نتیجه همان موقعیت ثبت می‌شود؛ آن را عدد درست تلقی نکنید. callback و schema اختیاری تکمیلی‌اند؛ ساخت abstraction تقلیدی برای فهم نخستین invoke ضروری نیست.
