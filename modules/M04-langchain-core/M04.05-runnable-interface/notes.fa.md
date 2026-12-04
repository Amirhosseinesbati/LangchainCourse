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
