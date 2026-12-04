# PromptBench — آزمایش علمی پرامپت
پروژه مستقل M03. سه روش روی یک مجموعه ثابت: baseline کلیدواژه‌ای واقعی، Zero-shot و Few-shot واقعی. داده ۲۴ تیکت تألیفی و غیرحساس: شش demo، شش dev، دوازده test. هر سه کلاس در داده آزمون حضور دارند.

```bash
python -m projects.promptbench.solution --method baseline --split dev
python -m pip install -r environments/m04/requirements.in
python -m projects.promptbench.solution --method compare --split dev
```
دستور compare روی dev حداکثر ۱۲ درخواست هزینه‌دار دارد (دو روش مدل × شش رکورد)، روی test حداکثر ۲۴. فایل .env خصوصی در ریشه ریپو و مدل سازگار لازم است. انتخاب روش و تأیید هزینه در CLI است، نه شرط‌های تکراری در کد آموزشی. درخواست‌ها بدون retry هستند. اجرای زنده تأیید نشده است.

## گزارش
Accuracy و confusion هر روش، پاسخ‌های نامعتبر، مدت wall-clock هر درخواست، usage در صورت گزارش سرویس و hash پیام‌ها ثبت می‌شود. پاسخ غیرمجاز یا ناقص غلط است و از مخرج حذف نمی‌شود. اگر transport شکست خورد آزمایش متوقف می‌شود؛ نتیجه ناقص را benchmark کامل معرفی نکنید. هزینه واقعی را با تعرفه همان مدل و زمان اجرا حساب کنید؛ usage گمشده صفر نیست. داده test برای تنظیم پرامپت استفاده نشود. مدل و داده ثابت‌اند؛ فقط demonstration تفاوت دارد. داده کوچک آموزشی است و مقایسه آماری فراگیر نیست.

## تمرین و معیار (۱۰۰)
baseline و داده ۲۰، پیاده‌سازی Zero/Few-shot ۲۵، معیار و پاسخ نامعتبر ۲۵، تحلیل خطا و بودجه ۲۰، تکرارپذیری ۱۰. ابتدا starter را کامل کنید. سپس روی dev پرامپت را تغییر دهید و خطاهای معنا را تحلیل کنید. در پایان test را فقط یک بار برای مقایسه روش تثبیت‌شده اجرا کنید.
منابع: https://docs.avalai.org/en/guides/prompt-engineering و https://docs.avalai.org/en/guides/evals (بررسی 2026-12-04).
