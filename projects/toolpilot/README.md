# ToolPilot — دستیار مدیریت وظایف
پروژه P02 پس از M05. یک مدل می‌تواند وظایف را بخواند و پیشنهاد تکمیل کند؛ SQLite و Python منبع واقعیت هستند. داده نمونه ساختگی است اما پایگاه داده، عملیات و تغییر وضعیت واقعی‌اند.

## شروع ساده
```bash
python -m projects.toolpilot.solution
```
دو وظیفه در SQLite حافظه‌ای ایجاد می‌شوند؛ viewer مجوز تکمیل ندارد و اجرای مجازِ نمونه محلی وظیفه اول را تکمیل می‌کند. اجرای دوباره بر روی همان وظیفه اثری ندارد. این demo بدون مدل و بدون ذخیره بیرونی است. برای ذخیره ماندگار فقط یک مسیر آموزشی جدا بدهید:
```bash
python -m projects.toolpilot.solution --db practice.db --add "Review lesson"
python -m projects.toolpilot.solution --db practice.db
```
فایل practice.db را وارد Git نکنید.

## مدل واقعی و مرز مجوز
```bash
python -m projects.toolpilot.solution --role viewer --question "List the tasks"
python -m projects.toolpilot.solution --role editor --question "Complete task 1"
```
محیط M04 و .env خصوصی لازم است. حداکثر چهار درخواست با ۱۲۰ توکن خروجی و چهار ابزار در هر اجرای مدل. فراخوانی تکمیل از مدل فقط یک پیشنهاد است؛ شناسه دقیق و نقش از طرف میزبان بررسی می‌شوند و برای هر تغییر، تأیید جداگانه گرفته می‌شود. viewer حتی ابزار نوشتن را دریافت نمی‌کند. نتیجه نهایی وضعیت واقعی SQL است، نه ادعای مدل. role یک آرگومان میزبان در برنامه محلی آموزشی است، نه احراز هویت امنیتی یک سرویس چندکاربره. اتصال زنده و کیفیت انتخاب خودکار ابزار هنوز تأیید نشده‌اند.

## تمرین و ارزیابی
ابتدا starter و SQLite را کامل کنید، سپس @tool و bind_tools را اضافه کنید. درخواست بدون approval، شناسه غلط و تکمیل تکراری را امتحان کنید. چرخه دستی را با M05.04 مقایسه کنید. معیار: SQL واقعی و persistence ۲۵، مجوز و تأیید ۲۵، ارتباط ToolMessage و سقف حلقه ۲۵، آزمایش/گزارش ۱۵، سادگی و خوانایی ۱۰. برای سطح پیشرفته audit receipt، tenant isolation و authorization واقعی در M18–M19 اضافه می‌شوند؛ این نسخه سرویس آماده تولید نیست.
منبع: https://docs.avalai.org/en/guides/function-calling (بررسی 2026-12-04).
