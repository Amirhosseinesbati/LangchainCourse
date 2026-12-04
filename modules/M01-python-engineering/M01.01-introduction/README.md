# M01.01 — معرفی دوره و راه‌اندازی محیط

وضعیت: pilot draft (آماده بازبینی، نه ضبط نهایی). سطح: Core. پیش‌نیاز: کار با فایل و مرورگر. زمان پیشنهادی: ۲۵ تا ۳۵ دقیقه؛ در صورت نیاز نصب به ویدیوی جدا تقسیم شود.

اهداف: تفاوت model/harness/runtime/observability را توضیح دهد؛ از ریشه ریپو چک محیط را اجرا کند؛ تفاوت پاسخ مدل و عمل ابزار را بشناسد؛ بداند چگونه API key را محرمانه نگه دارد.

[جزوه](notes.fa.md) · [سناریو](lesson-plan.md) · [اسلاید منبع](slides/lecture.md) · [تمرین](exercises.md) · [پاسخ](solutions.md) · [منابع](references.md)

از ریشه مخزن:
```bash
python -m shared.environment
python -m unittest discover -s tests -v
```

خروجی نمونه Python 3.13 و پیام Python baseline OK. نیازی به نصب LangChain یا API key برای این جلسه نیست.
