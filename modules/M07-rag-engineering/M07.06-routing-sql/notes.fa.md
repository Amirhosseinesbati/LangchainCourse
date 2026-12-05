# Routing، Metadata Filtering و Text-to-SQL

## هدف

مسیر lexical/dense و structured query را انتخاب و اجرای SQL را به قرارداد امن و محدود بسپارید. مثال‌ها بر داده تألیفی فروشگاه و موتور دانش فارسی بنا شده‌اند، نه داده واقعی شخصی. برای فهم الگوریتم، مسیر محلی را از مدل واقعی و نتیجه پژوهش جدا می‌کنیم.

## Routing منطقی و معنایی

Router نیاز پرسش را به مجموعه ابزارهای مجاز نگاشت می‌کند. logical routing بر schema/قواعد و semantic routing بر شباهت embedding متکی است. router ممکن است اشتباه کند؛ route و دلیل خطا را ثبت کنید.

## Query construction

در کتاب ساخت query برای داده ساختاریافته و فیلتر metadata مطرح است. فیلتر باید محدودیت business را با ACL مستقل ترکیب کند؛ مدل حق انتخاب tenant یا مجوز ندارد. ارزیابی با نمونه پرسش‌های تاریخ، دسته و مقدار.

## Text-to-SQL محدود

به جای اجرای SQL آزاد تولیدشده، از خروجی ساختاریافته مدل برای intent و پارامتر استفاده می‌کنیم. کامپایلر allowlist SQL پارامتری تولید می‌کند. مدل نمی‌تواند table، SQL keyword یا tenant را کنترل کند. این تمرین روش محدود text-to-SQL است، نه اجرای arbitrary SQL.

## دفاع چندلایه

role فقط‌خواندنی، limit، timeout، schema محدود، RLS و کنترل هزینه در production لازم‌اند. parser یا regex به تنهایی مرز امنیتی نیست. SQLite آزمایشگاهی از query_only و پارامترها استفاده می‌کند؛ جایگزین authorization سرور نیست.

## آزمایش عملی

### ۱. داده و فیلتر metadata

### ۲. SQL واقعی با SQLite و برنامه ساختاریافته

### ۳. قرارداد مسیر

### ۴. Logical router مدل واقعی؛ SQL ثابت و پارامتری

### ۵. Semantic routing واقعی با embedding و prototype

کد کامل در نوت‌بوک مستقل است. نتیجه هر مرحله را با شناسه سند، qrels، خطا و محدودیت گزارش کنید. مدل واقعی باید با حساب سازگار اجرا شود؛ خروجی از پیش ساخته نمی‌شود.

## تمرین و مرور

1. پرسش شمارش سفارش و پرسش سیاست مرجوعی را route کنید.
2. ورودی دارای quote و SQL-like text را به پارامتر بدهید.
3. مدل را وادار به route اشتباه کنید و خطای قابل ردیابی ثبت کنید.

## معیار بررسی

- اولی structured و دومی document است؛ ambiguity ممکن است نیاز clarification داشته باشد.
- از placeholder استفاده کنید؛ جدول و دستور ثابت است.
- مدل فقط schema مجاز تولید می‌کند و tenant از caller می‌آید.

## مثال حل‌شده: SQL پارامتری و جداسازی tenant

جدول آزمایش سه سفارش دارد: tenant a یک paid با مبلغ 100 و یک pending با مبلغ 50 و tenant b یک paid با مبلغ 999. برای پرسش مجموع سفارش paid در tenant a، plan مسیر sum_orders و status paid دارد و مقدار 100 برمی‌گردد. نام tenant هرگز از مدل استخراج نمی‌شود. رشته شبیه SQL injection که به پارامتر tenant داده شود، با هیچ ردیفی منطبق نیست. این کنترل به‌تنهایی جای RLS و authentication را نمی‌گیرد.

قطعه منتخب برای مرور (بخش‌های قبلی نوت‌بوک را ابتدا اجرا کنید):

```python
plan = Plan(route="sum_orders", status="paid")
assert execute_plan(plan, "a", "") == 100
```

SQL واقعی SQLite؛ route و status از allowlist. پیش از سلول cleanup اجرا شود.
