# Evaluation، Benchmarking و Freshness

## هدف

retrieval و generation را جدا ارزیابی کنید و regression، version freshness، latency و abstention را در یک گزارش قابل تکرار ثبت کنید. مثال‌ها بر داده تألیفی فروشگاه و موتور دانش فارسی بنا شده‌اند، نه داده واقعی شخصی. برای فهم الگوریتم، مسیر محلی را از مدل واقعی و نتیجه پژوهش جدا می‌کنیم.

## داده و split

qrels بر اساس پرسش و مجموعه اسناد مرتبط از پیش تعیین می‌شود. dev برای تنظیم و test برای گزارش نهایی. یک corpus کوچک تألیفی فقط smoke test است. پرسش‌های فارسی، انگلیسی، چندگامی، ناموجود و متعارض را جدا گزارش کنید.

## سنجه retrieval

Precision@k جایگاه مرتبط بر k؛ Recall@k نسبت شواهد مرتبط بازیابی‌شده به کل relevant؛ MRR معکوس رتبه اولین hit؛ nDCG ارزش رتبه و relevance درجه‌بندی‌شده را می‌سنجد. پرسش بدون relevant در recall تعریف جدا می‌خواهد.

## سنجه generation

Answer correctness با حقیقت مرجع؛ faithfulness با evidence؛ citation precision با صحت ارجاع؛ abstention accuracy برای سؤال ناموجود. judge را با برچسب انسانی کالیبره کنید. exact match برای پاسخ آزاد محدود است.

## Freshness و latency

سند قدیمی ممکن است شباهت بالا داشته باشد ولی نامعتبر باشد. version و as-of time و tombstone را در قرارداد ثبت کنید. P50/P95 با نمونه کافی و warmup گزارش شود؛ latency کوچک آزمایشگاهی ادعای SLA نیست.

## Regression و ablation

یک تغییر در هر آزمایش، corpus/model/config ثابت، گزارش per-query و macro average. هزینه embedding، reranking و generation جدا. trace بدون اطلاعات حساس. LangSmith evaluation در M16 عمیق‌تر بررسی می‌شود.

## آزمایش عملی

### ۱. qrels و baseline

### ۲. nDCG و freshness

### ۳. گزارش واقعی آفلاین و unanswerable جدا

### ۴. اجرای واقعی روش‌های retrieval و generation

کد کامل در نوت‌بوک مستقل است. نتیجه هر مرحله را با شناسه سند، qrels، خطا و محدودیت گزارش کنید. مدل واقعی باید با حساب سازگار اجرا شود؛ خروجی از پیش ساخته نمی‌شود.

## تمرین و مرور

1. nDCG رتبه معکوس را دستی محاسبه کنید.
2. سند قدیمی با متن مشابه را اضافه و freshness را بررسی کنید.
3. مقایسه sparse/dense/hybrid را با dev/test و گزارش خطا اجرا کنید.

## معیار بررسی

- در relevance درجه‌ای رتبه سند مهم‌تر به DCG وزن بالاتر می‌دهد.
- سند آخرین نسخه معتبر برای as-of انتخاب می‌شود؛ حذف باید مانع بازگشت شود.
- سنجه‌ها، per-query failure و هزینه را ثبت کنید؛ test برای تنظیم استفاده نشود.

## مثال حل‌شده: ارزیابی و اثر نسخه

اگر دو سند relevant داشته باشیم و رتبه اول فقط یکی از آن‌ها باشد، Precision@3 برابر 1/3، Recall@3 برابر 1/2 و MRR@3 برابر 1 است. برای nDCG با درجات 3 و 1، رتبه درست مقدار 1 و رتبه معکوس کمتر از 1 دارد. در آزمایش نسخه ۲ جای نسخه ۱ را می‌گیرد و در نسخه ۳ tombstone باعث حذف نتیجه می‌شود. پرسش فاقد qrels را با معیار امتناع و false positive بررسی کنید، نه Recall تقسیم بر صفر.

قطعه منتخب برای مرور (بخش‌های قبلی نوت‌بوک را ابتدا اجرا کنید):

```python
assert ndcg(["a","b"], {"a":3,"b":1}) == 1
assert latest(records, 2)[0]["version"] == 2
assert latest(records, 3) == []
```

تغییر نسخه یک آزمون جدا از کیفیت شباهت است.
