# Context Compression، Citations و Abstention

## هدف

شواهد را در budget مشخص انتخاب و compression قابل استناد، citation validation و abstention طراحی کنید. مثال‌ها بر داده تألیفی فروشگاه و موتور دانش فارسی بنا شده‌اند، نه داده واقعی شخصی. برای فهم الگوریتم، مسیر محلی را از مدل واقعی و نتیجه پژوهش جدا می‌کنیم.

## Context budget

محدودیت context شامل system، تاریخچه، پرسش، evidence و خروجی است. بودجه نویسه در نمونه محلی proxy است؛ tokenizer واقعی مدل برای token budget لازم است. قطعه‌ای که نصف می‌شود ممکن است معنا یا negation از دست بدهد.

## Compression

extractive compression جمله یا span اصلی را نگه می‌دارد و قابل بازبینی است. abstractive compression خلاصه تولید می‌کند و ممکن است اطلاعات را تغییر دهد. summary نباید جای شاهد خام را بگیرد؛ source و offset حفظ شوند.

## Citations

شناسه سند، نسخه، locator و quote دقیق به بازبینی کمک می‌کنند. پس از generation، schema و membership و substring بررسی می‌شوند. این آزمون‌ها entailment را ثابت نمی‌کنند؛ claim-level annotation جدا لازم است.

## Abstention

در absence، conflict، یا ناکافی بودن evidence مدل باید امکان abstain داشته باشد. coverage/accuracy و نرخ امتناع را روی answerable/unanswerable جدا اندازه بگیرید. threshold similarity جهانی نیست و بر اساس dev تنظیم می‌شود.

## آزمایش عملی

### ۱. شواهد و بودجه نویسه

### ۲. compression استخراجی با span

### ۳. Quote membership و حد اعتبار

### ۴. generation واقعی با evidence محدود

کد کامل در نوت‌بوک مستقل است. نتیجه هر مرحله را با شناسه سند، qrels، خطا و محدودیت گزارش کنید. مدل واقعی باید با حساب سازگار اجرا شود؛ خروجی از پیش ساخته نمی‌شود.

## تمرین و مرور

1. بودجه را آنقدر کم کنید که شاهد کامل جا نشود.
2. یک نقل صحیح با claim نادرست بسازید و محدودیت validator را توضیح دهید.
3. دو نسخه متعارض را با metadata معتبر تفکیک کنید.

## معیار بررسی

- از حذف بی‌صدا یا بریده‌شدن شاهد اجتناب کنید؛ نتیجه خالی abstain است.
- validator substring فقط نقل را کنترل می‌کند، نه صحت claim.
- نسخه در retrieval scope تعیین و با source ثبت شود؛ تعارض را پنهان نکنید.

## مثال حل‌شده: اعتبار ارجاع و محدودیت validator

اگر بودجه کمتر از طول کامل شاهد باشد، pack آن را حذف می‌کند نه اینکه نقل ناقص بسازد. compression استخراجی span و offset اصلی را ثبت می‌کند. در پروژه پایدار، quote_start و quote_end نسبت به متن استخراج‌شده section و locator آن‌اند، نه بایت‌های PDF. با quote واقعی و claim نادرست، validator هنوز می‌تواند قبول کند؛ سنجش entailment باید جدا باشد. پروژه اجرایی به نقل دقیق محدود است.

قطعه منتخب برای مرور (بخش‌های قبلی نوت‌بوک را ابتدا اجرا کنید):

```python
ctx = pack([by_id["returns"]], 500)
assert pack(ctx, 1) == []
assert validate(valid, ctx) == valid
```

بودجه نویسه در این درس proxy است، نه token count.
