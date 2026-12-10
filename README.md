# مرور پیش‌نویس کامل دوره

[راهنمای فارسی مدرس: ترتیب خواندن و اجرای ۱۴۹ درس](docs/production/instructor-review.fa.md) · [معیار پذیرش](docs/standards/course-definition-of-done.md). این نسخه برای بازبینی است، نه ضبط یا انتشار. یادداشت‌های تاریخی بازطراحی پایین‌تر آمده‌اند.

# شروع مطالعه در شاخهٔ بازطراحی دوره

[شروع سریع دستیار سفارش](modules/M01-python-engineering/M01.01-introduction/notebooks/first-assistant.ipynb) · [مسیر مطالعه](docs/learning-paths.md) · [برنامه و نوت‌بوک‌های ۱۴۹ درس](docs/detailed-plans/README.md) · [محیط‌های قفل‌شده](environments/README.md)

وضعیت‌های تولید در ادامه سابقهٔ دوره را ثبت می‌کنند. نسخهٔ بازطراحی و آزمون‌های قابل بازتولید در [گزارش این شاخه](docs/production/curriculum-refactor.md) آمده‌اند.

# بازسازی Modern Editorial — v4

جهت طراحی اول با تأیید مالک انتخاب شد. [استاندارد بصری جدید](docs/standards/visual-design-v4.md)؛ [گزارش بازسازی](docs/production/editorial-v4-status.md). نام ارائه‌دهنده فقط در بخش فنی. تولید M06 تا رفع ایرادهای محتوایی M01–M05 متوقف است. خروجی‌های پیشین هنوز نهایی نیستند؛ اجرای جدید رسانه‌ها باید در Git تأیید شود.

# وضعیت بازبینی v3 — 2026-12-04

مالک دوره ظاهر جزوات و اسلایدهای فعلی و پیچیدگی اضافی بعضی مثال‌ها را نپذیرفته است. تمام خروجی‌های M01–M05 پیش‌نویس نیازمند اصلاح‌اند؛ تولید M06 متوقف است. [فلسفه آموزشی v3](docs/standards/pedagogy-v3.md) و [طراحی بصری v3](docs/standards/visual-design-v3.md) معیار جدید هستند. نمونه نخست real-first: [نوت‌بوک M04.02](modules/M04-langchain-core/M04.02-chat-models/notebooks/lab.ipynb). اجرای زنده هنوز تأیید نشده است؛ کد واقعی به‌جای mock-only در مسیر اصلی آموزش قرار دارد. پیش‌نمایش بصری مستقل برای بازبینی مالک ارائه می‌شود؛ فایل‌های فعلی درس هنوز طراحی قدیمی‌اند.

# LangChain & Agentic AI Engineering Masterclass

دوره فارسی ویدئویی، Python-only، از مبانی تا مهندسی Production و پژوهش. وضعیت: پیش‌نویس طراحی و پایلوت؛ هنوز انتشار آموزشی نهایی نیست.

## شروع
- [سند بنیادین](docs/course-design.md)
- [سرفصل 149 واحدی](docs/curriculum.md)
- [نقشه دانش](docs/knowledge-map.yaml)
- [مسیر یادگیری](docs/learning-paths.md)
- [استاندارد تولید](docs/standards/lesson-standard.md)
- [جلسه آزمایشی M01.01](modules/M01-python-engineering/M01.01-introduction/README.md)

برای پایلوت Python 3.12 یا 3.13، Git و یک ویرایشگر کافی است. از ریشه ریپو:

```bash
python -m shared.environment
python -m unittest discover -s tests -v
```

هیچ API key یا پرداختی برای این پایلوت لازم نیست. وابستگی‌های LangChain در درس‌های مربوطه پس از تست نسخه‌ها اضافه می‌شوند. فایل کتاب تجاری و کلیدهای API منتشر نمی‌شوند. مجوز نهایی انتشار محتوا و کد در انتظار تصمیم مالک است.

## سیاست تولید
همه مطالب قبل از ضبط آماده می‌شوند. [چرخه تولید سراسری](docs/course-production-plan.md) · [معیار اتمام کل دوره](docs/standards/course-definition-of-done.md) · [هویت بصری پیشنهادی](docs/standards/visual-design-system.md)

## برنامه تفصیلی
- [طرح ۱۴۹ واحد](docs/detailed-plans/README.md)
- [بانک پروژه‌ها](projects/project-briefs.md)
- [محدودیت‌های ممیزی](docs/audit/planning-verification.md)

## ممیزی منابع در سطح واحد (پیش‌نویس)
- [نگاشت منابع ۱۴۹ واحد](docs/audit/unit-source-map.md) و [داده ساختاریافته](docs/audit/unit-source-map.json)
- [سیاست نسخه و پایداری API](docs/audit/api-stability-and-version-policy.md)
- [فرایند اعتبارسنجی منابع](docs/audit/source-verification-protocol.md) و [وابستگی‌های تکمیلی](docs/audit/dependency-review.md)

این نگاشت نشان‌دهنده مطالعه کامل منابع یا تست سازگاری نیست؛ وضعیت هر منبع در registry ثبت شده است.

## اجرای مدل‌ها با AvalAI
AvalAI ارائه‌دهنده پیش‌فرض اجرای واقعی مدل‌های دوره است. فایل `.env.example` را به `.env` کپی کنید و کلید اختصاصی خودتان را فقط محلی وارد کنید. حالت پیش‌فرض `AVALAI_LIVE=0` است؛ قالب نوت‌بوک بدون هزینه و بدون کلید اجرا می‌شود. برای اجرای واقعی علاوه بر تنظیم محیط، سلول اختیاری را صریحاً فعال کنید. [راهنمای provider](docs/standards/model-provider.md) · [قالب نوت‌بوک](templates/lesson/notebooks/lab.ipynb) · [استاندارد نوت‌بوک](docs/standards/notebook-standard.md) · [خط تولید محتوا](docs/standards/content-factory.md). نسخه وابستگی‌های SDK هنوز قفل و اعتبارسنجی نشده است.

## تولید محتوای M01 — پیش‌نویس
- [شش بسته درس، نوت‌بوک، جزوه و اسلاید منبع](modules/M01-python-engineering/README.md)
- [گزارش وضعیت تولید](docs/production/M01-production-status.md)
- [راهنمای ساخت PPTX و PDF](scripts/README.md)

Root uv.lock صرفاً baseline بدون وابستگی را ثبت می‌کند. هنوز قفل SDKها یا مجوز ضبط وجود ندارد.

## تولید محتوای M02 — پیش‌نویس
- [هشت واحد مبانی مدل زبانی](modules/M02-llm-foundations/README.md)
- [گزارش وضعیت تولید](docs/production/M02-production-status.md)
- [استاندارد فونت و محتوای بصری](docs/standards/visual-design-system.md)

تمام مثال‌های اصلی M02 آفلاین هستند. مسیر NumPy/PyTorch اختیاری و نیازمند تثبیت وابستگی‌هاست. فایل‌های اسلاید منبع با موتور وزیرمتن و چیدمان فرمول/نمودار/ماتریس ساخته می‌شوند؛ خروجی‌ها هنوز باید بازبینی شوند.

## تولید M03 — تعامل مستقیم و مهندسی پرامپت
- [هفت درس، جزوه و نوت‌بوک](modules/M03-prompt-engineering/README.md)
- [گزارش تولید](docs/production/M03-production-status.md)
- [راهنمای تست زنده محلی و محدود AvalAI](docs/standards/live-api-testing.md)

هیچ کلید واقعی در پروژه قرار ندهید. اجرای CI و Run All آفلاین است. دسترسی مدل/route و نسخه SDK هنوز با API واقعی تأیید نشده.

## تولید M04 — هسته LangChain
- [هفت درس، جزوه و نوت‌بوک](modules/M04-langchain-core/README.md)
- [محیط مستقل SDK](environments/m04/README.md)
- [گزارش تولید](docs/production/M04-production-status.md)

آزمایش‌های M04 از API واقعی LangChain و مدل/HTTP ساختگی استفاده می‌کنند. نسخه‌های مستقیم SDK مشخص شده‌اند، اما قفل کامل وابستگی و تأیید سرویس زنده AvalAI باقی مانده‌اند.

## تولید M05 — ابزارها و کنترل اجرا
- [شش درس و نوت‌بوک](modules/M05-tools-integrations/README.md)
- [ToolPilot](modules/M05-tools-integrations/project/README.md)
- [گزارش تولید](docs/production/M05-production-status.md)

آزمایش‌های محلی و SDK mock؛ بدون درخواست زنده AvalAI. استفاده مجدد از محیط M04.

## اصلاح اساسی روش تولید (v2)
**تولید M06 به بعد تا بررسی اصلاحات ۳۴ واحد قبلی متوقف است.** نوت‌بوک‌ها مستقل و پیاده‌سازی‌ها در سلول‌های خود فایل هستند. جزوه PDF و اسلایدهای PPTX/PDF باید در مسیر هر درس وجود داشته باشند؛ فایل JSON و Markdown منبع هستند و artifact موقت CI جای فایل واقعی را نمی‌گیرد.

[دسترسی مستقیم فایل‌های آموزشی](docs/production/student-files.md) · [گزارش اصلاح](docs/production/notebook-remediation.md) · [استاندارد نوت‌بوک مستقل](docs/standards/notebook-standard.md). همه خروجی‌ها پیش‌نویس تا تأیید علمی/بصری و بازبینی کل دوره. هیچ مجوز ضبطی صادر نشده است.
