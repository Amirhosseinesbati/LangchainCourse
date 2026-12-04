# M01.03 — Python پیشرفته و طراحی نرم‌افزار

هدف: با composition و تزریق وابستگی، منطق پردازش را از I/O جدا کنید؛ generator و context manager را توضیح دهید.

## چرا ساختار مهم است؟
اگر یک تابع هم فایل بخواند، هم مدل فراخوانی کند، هم پاسخ را parse کند و هم پایگاه داده را تغییر دهد، تست مستقل دشوار می‌شود. مرزهای قابل تست را قبل از پیچیده شدن سیستم ایجاد می‌کنیم. یک تابع خالص برای پردازش داده و یک adapter برای منبع داده جداست.

## کلاس و شیء
کلاس نوع جدیدی تعریف می‌کند که داده و رفتار مرتبط را کنار هم قرار می‌دهد. self مرجع نمونه است. متغیر کلاس بین نمونه‌ها مشترک است؛ state قابل تغییر را بی‌دلیل روی کلاس قرار ندهید. در OrderService وابستگی reader در سازنده دریافت می‌شود. این composition و dependency injection است: سرویس مجبور نیست بداند داده از فایل، SQLite یا fixture آمده است. inheritance فقط وقتی مفید است که رابطه رفتاری واقعی و قرارداد جایگزینی وجود داشته باشد.

## SOLID منتخب
Single Responsibility یعنی تغییر یک دلیل اصلی داشته باشد، نه اینکه هر تابع فقط یک خط باشد. Open/Closed با امکان افزودن adapter بدون تغییر سرویس. Liskov یعنی پیاده‌سازی جایگزین قرارداد رفتار را نشکند. Interface Segregation یعنی مصرف‌کننده فقط به عملیات لازم وابسته باشد. Dependency Inversion یعنی منطق سطح بالا به قرارداد وابسته باشد نه جزئیات I/O. این اصول راهنما هستند، نه الزام ایجاد ده‌ها کلاس.

## exception و cleanup
Exception نشان‌دهنده شکست عملیات است. فقط خطاهایی را بگیرید که می‌توانید به‌شکل معنی‌دار مدیریت کنید. broad except بدون re-raise خطا را پنهان می‌کند. finally و context manager برای آزادسازی منابع مفیدند. with open فایل را حتی هنگام exception می‌بندد. در برنامه agentic شکست ابزار را به نتیجه خطای صریح تبدیل کنید؛ ادعای موفقیت ممنوع.

## iterator، generator و decorator
Iterator با next مقدار بعدی می‌دهد و در پایان StopIteration رخ می‌دهد. Generator با yield تولید را lazy می‌کند؛ حافظه کمتر برای جریان داده اما مصرف معمولاً یک‌بار است. Generator تمام داده را از قبل تولید نمی‌کند. Decorator تابع یا کلاس را با رفتار اضافه می‌پوشاند؛ با functools.wraps metadata تابع را حفظ کنید. این مفهوم بعداً در @tool و middleware دیده می‌شود؛ decorator الزاماً خود تابع را فوراً اجرا نمی‌کند.

## مثال
OrderService(reader) دو مسئولیت جدا را ترکیب می‌کند: reader دریافت داده و summarize_orders پردازش. یک lambda حاوی داده ساختگی می‌تواند تست را بدون اتصال شبکه اجرا کند. در Production این reader ممکن است خطا، pagination یا مجوز داشته باشد؛ fixture تضمین عملکرد adapter واقعی نیست.

## آزمایش عملی
نوت‌بوک مستقل همراه؛ داده‌های نمونه محلی و تمام پیاده‌سازی آموزشی داخل خود فایل‌اند.

## وضعیت منابع
تکمیلی؛ رابطه مفهومی با composition فصل ۱ کتاب، نه پوشش مستقیم تمام OOP.
[جزئیات منابع](references.md). محتوای پیش‌نویس؛ بررسی مدرس و بازبینی نهایی باقی است.


## مثال: ابتدا تابع، سپس abstraction در صورت نیاز

```python
def summarize_orders(rows):
    totals = {}
    for row in rows:
        item = row["item"]
        totals[item] = totals.get(item, 0) + row["quantity"]
    return totals
```

اگر فقط یک فایل داریم، یک تابع خواندن و یک تابع پردازش کافی است. وقتی منبع داده تغییرپذیر است، می‌توان reader را به سرویس داد. کلاس OrderService در نوت‌بوک دقیقاً برای نمایش این نیاز است، نه الگوی اجباری هر پروژه.

```python
class OrderService:
    def __init__(self, reader):
        self.reader = reader
    def summary(self):
        return summarize_orders(self.reader())

reader = lambda: [{"item": "book", "quantity": 2}]
print(OrderService(reader).summary())
```

خروجی book=2 است. اگر reader از فایل JSON بخواند، تابع summary تغییر نمی‌کند. اگر reader خطا بدهد، خطا را پنهان نکنید. این مثال composition است؛ inheritance لازم نیست.

## Generator و decorator در عمل

```python
def numbers():
    yield 1
    yield 2
g = numbers()
print(next(g))
print(list(g))
```

خروجی ۱ و [۲] است؛ generator بعد از مصرف تمام می‌شود. برای پردازش جریان اسناد مفید است. decorator برای افزودن رفتار مشترک استفاده می‌شود؛ در درس ابزارها @tool قرارداد تابع را در SDK ثبت می‌کند. استفاده از decorator جای توضیح منطق تابع نیست.

## مرور و تمرین

اگر یک تابع کوچک فقط یک کار می‌کند، class اضافه لازم نیست. اگر چند منبع داده با قرارداد مشترک دارید، composition می‌تواند تغییر را محدود کند. یک reader خطادار را با FileNotFoundError امتحان کنید؛ چرا بازگرداندن نتیجه موفق غلط است؟ چون خطا باید در مرز I/O قابل تشخیص باشد.
