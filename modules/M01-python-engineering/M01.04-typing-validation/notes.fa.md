# M01.04 — Typing، Pydantic و JSON Schema

هدف: تفاوت type hint، dataclass و runtime validation را توضیح دهید و ورودی نامعتبر را با schema رد کنید.

## مشکل قرارداد داده
مدل یا API ممکن است JSON معتبر اما داده نامعتبر بدهد. برای مثال quantity='3' رشته است، quantity=0 خارج از دامنه و extra field ممکن است نشان‌دهنده انحراف قرارداد باشد. Syntax، type و business rule سه سطح متفاوت هستند.

## Type hints و type checker
نشانه list[dict[str, int]] برای ابزارهای تحلیل استاتیک و خوانایی مفید است اما Python به‌طور معمول آن را در runtime enforce نمی‌کند. نوع‌نویسی جای تست یا validation را نمی‌گیرد. Protocol قرارداد ساختاری را مشخص می‌کند و TypedDict شکل dict را برای ابزار بررسی نوع بیان می‌کند؛ این دو نیز به‌خودی‌خود parser ورودی خارجی نیستند.

## Dataclass
@dataclass تولید init/repr/eq را ساده می‌کند. frozen=True انتساب مستقیم attribute را محدود می‌کند، اما تغییرناپذیری عمیق همه محتوا را تضمین نمی‌کند. dataclass می‌تواند با __post_init__ قیدهای سفارشی اجرا کند؛ بدون آن تضمین validation وجود ندارد.

## Pydantic v2
BaseModel برای parse و validation در مرز خارجی مناسب است. model_validate داده را می‌پذیرد، model_dump شیء Python و model_json_schema schema می‌دهد. Pydantic در حالت عادی برخی coercionها دارد؛ strict=True برای مثال سفارش انتخاب می‌شود. extra='forbid' فیلد اضافی را رد می‌کند. Field(gt=0) قید دامنه را می‌افزاید. برای داده نامطمئن، خطاهای ValidationError را در سطح مناسب مدیریت کنید؛ در گزارش عمومی داده حساس ورودی را چاپ نکنید.

## JSON Schema
schema قراردادی قابل تبادل برای شکل و محدودیت داده است. یک schema می‌تواند مشخص کند id و quantity عدد صحیح مثبت، item رشته و هر سه required باشند. JSON Schema و منطق تجاری معادل کامل هم نیستند؛ مثلاً موجودی انبار یا مجوز تغییر سفارش نیازمند بررسی سیستم است. Structured output مدل نیز جای validation و authorization را نمی‌گیرد.

## مثال
یک نمونه مبتنی بر کتابخانه استاندارد در normalize_order و نمونه Pydantic v2 در نوت‌بوک وجود دارد. نمونه Pydantic در صورت نصب وابستگی اجرا می‌شود؛ حالت بدون وابستگی صریحاً فقط مثال استاندارد را اجرا می‌کند. برای مسیر نهایی، نسخه و dependency lock باید اعتبارسنجی شوند.

## آزمایش عملی
نوت‌بوک مستقل همراه؛ داده‌های نمونه محلی و تمام پیاده‌سازی آموزشی داخل خود فایل‌اند.

## وضعیت منابع
فصل ۱ ص ۱۳–۱۶ و فصل ۸ ص ۱۷۳–۱۷۶ به‌عنوان محل مطالعه بعدی؛ این واحد Python/Pydantic تکمیلی است و متن آن بخش‌ها در این پاس کامل خوانده نشده.
[جزئیات منابع](references.md). محتوای پیش‌نویس؛ بررسی مدرس و بازبینی نهایی باقی است.


## مثال سه سطح اعتبار

```python
def double(n: int) -> int:
    return n * 2

print(double(3))
print(double("3"))
```

خروجی ۶ و رشته 33 است؛ type hint به تنهایی runtime validator نیست. dataclass نیز بدون قید اضافه ممکن است داده غلط را بپذیرد.

```python
from pydantic import BaseModel, ConfigDict, Field

class Order(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    id: int = Field(gt=0)
    item: str = Field(min_length=1)
    quantity: int = Field(gt=0)

order = Order.model_validate(
    {"id": 1, "item": "book", "quantity": 3}
)
print(order.model_dump())
print(Order.model_json_schema())
```

Pydantic نوع و قید را بررسی می‌کند؛ schema برای رابط خارجی مفید است. در محیط این درس Pydantic v2 لازم است.

| داده | نتیجه |
|---|---|
| quantity=3 | پذیرفته |
| quantity="3" | رد در strict |
| quantity=True | رد |
| quantity=0 | رد |
| quantity=5, stock=2 | schema معتبر، منطق دامنه نامعتبر |

## مرور و خودآزمایی

قید موجودی در پایگاه داده باید جداگانه بررسی شود. چرا JSON معتبر کافی نیست؟ زیرا نحو فقط ساختار عمومی را تضمین می‌کند. چرا type hint مهم است؟ برای خوانایی و ابزارهای بررسی نوع؛ نه احراز مجوز. برای مدل با field اضافی admin=True انتظار رد در extra=forbid داریم.

## مرز درس و پروژه

Pydantic v2 برای اجرای کامل لازم است. در نوت‌بوک متغیر HAS_PYDANTIC میراث نسخه قدیمی است و چون import اجباری است، نشان‌دهنده مسیر اختیاری واقعی نیست؛ در بازنویسی بعدی می‌توان شرط‌های باقیمانده آن را حذف کرد. قرارداد strict تعداد صحیح مثبت و منطق موجودی دو کنترل جدا هستند.
