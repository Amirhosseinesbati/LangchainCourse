# M04.06 — LCEL، Composition و Branching

هدف: sequence، parallel و branch را برای جریان قطعی انتخاب و مسیر اجرا را تست کنید.

## imperative و declarative
در imperative ترتیب فراخوانی‌ها را در تابع می‌نویسیم؛ LCEL با | ارتباط بین componentها را بیان می‌کند. برای زنجیره ثابت، توصیف declarative امکان ترکیب و پشتیبانی استاندارد را ساده می‌کند. برای منطق پیچیده، تابع یا LangGraph ممکن است واضح‌تر باشد. LCEL به تنهایی state machine ماندگار نیست.

## Sequence
A | B | C یعنی خروجی هر مرحله ورودی بعدی. یک اشتباه رایج این است که dict ورودی را با string خروجی جایگزین کنیم و مرحله بعد همچنان کلید بخواهد. قرارداد نوع را در هر edge ثبت کنید.

## Parallel
RunnableParallel یک ورودی مشترک را به چند شاخه می‌دهد و dict خروجی را جمع می‌کند. مثال length و upper مستقل‌اند. parallel فقط وقتی مفید است که وابستگی داده‌ای بین شاخه‌ها نباشد. هزینه کل ممکن است جمع هزینه شاخه‌ها باشد و زمان کل به کندترین شاخه و سربار وابسته است؛ محدودیت سرویس مهم است.

## Branch
RunnableBranch شرط‌ها را به‌ترتیب بررسی و اولین مسیر منطبق را انتخاب می‌کند؛ مسیر default لازم است. برای تیکت دارای هم «پرداخت» و هم «ورود» اولویت billing انتخاب آموزشی است. برای router مدل‌محور کیفیت مسیریابی را جدا بسنجید. مسیرهای حساس باید guard قطعی داشته باشند.

## منابع
- https://reference.langchain.com/python/langchain-core/runnables
- https://reference.langchain.com/python/langchain-core/runnables/base/Runnable

## مثال واقعی: زنجیره مدل در کنار جریان قطعی

سه الگوی local در نوت‌بوک واقعاً روی Runnableهای کتابخانه اجرا می‌شوند. در بخش زنده، همان عملگر | قالب پیام، مدل و parser را ترکیب می‌کند. این آزمایش یک درخواست کوتاه دارد؛ تنها در صورت فعال بودن اجرای سلول API. در جریان قطعی، مدل لازم نیست. در برنامه‌ای که طبقه‌بندی زبان طبیعی می‌خواهد، مدل را اضافه می‌کنیم.

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
prompt = ChatPromptTemplate.from_template("Explain {topic} in one sentence.")
chain = prompt | model | StrOutputParser()
print(chain.invoke({"topic":"LCEL"}))
```

## مرور
Sequence وابستگی ترتیبی، Parallel شاخه مستقل با ورودی مشترک، Branch مسیر شرطی با default است. Parallel لزوماً سرعت بیشتری ندارد؛ شبکه و rate limit مهم‌اند. این درس جای LangGraph ماندگار را نمی‌گیرد.


## مثال حل‌شده: انتخاب الگوی مناسب

ورودی " abc " پس از normalize به "abc" و پس از upper به "ABC" تبدیل می‌شود. این Sequence است. برای دو خروجی مستقل، Parallel مناسب است:

```python
from langchain_core.runnables import RunnableLambda, RunnableParallel
parallel = RunnableParallel(
    length=RunnableLambda(len),
    upper=RunnableLambda(str.upper)
)
print(parallel.invoke("abc"))
```

خروجی قطعی {"length":3,"upper":"ABC"} است. در Branch نخستین شرط برقرار انتخاب می‌شود. در متن «پرداخت و ورود»، اولویت billing یک قرارداد آموزشی است؛ با جابه‌جایی شرط‌ها technical می‌شود. این دقت مدل زبانی نیست.

| نیاز | الگو | مثال |
|---|---|---|
| وابستگی | Sequence | normalize سپس upper |
| خروجی مستقل | Parallel | length و upper |
| انتخاب مسیر | Branch | billing یا technical |

اگر جزء اول dict بدهد و جزء دوم str بخواهد، تبدیل صریح لازم است. زمان دو شاخه با زمان فرضی ۲ و ۳ ثانیه در حالت ترتیبی حدود ۵ و همزمان ایده‌آل ۳ ثانیه است؛ سربار و rate limit واقعی باید اندازه‌گیری شوند. batch پیش‌فرض با API batch ارائه‌دهنده یکی نیست. Streaming زنجیره به قابلیت transform اجزا وابسته است. برای جریان کوتاه تابع ساده نیز انتخاب معتبر است.
