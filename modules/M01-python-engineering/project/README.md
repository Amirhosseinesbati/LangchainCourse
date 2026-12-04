# پروژه کوچک M01 — OrderLab (آفلاین)

هدف: ساخت منطق مشترک پردازش سفارش و خواننده injectable، قبل از اتصال API واقعی.

MVP: normalize_order، summarize_orders، OrderService، retry_read، bounded_map. داده ساختگی. تست‌های موجود در tests/test_m01_labs.py. اجرای پروژه با Python 3.12/3.13 و بدون کلید؛ از ریشه ریپو python -m unittest discover -s tests -v.

وظیفه دانشجو: ساخت reader فایل JSON، گزارش رکوردهای ردشده، ذخیره خلاصه در فایل، افزودن تست quantity=0 و عدم تغییر داده ورودی، محدودیت همزمانی ۲. در بخش async فقط خواندن شبیه‌سازی شود؛ عملیات نوشتنی دارای اثر جانبی را retry نکنید. نسخه کامل کلاینت API واقعی در M03، provider AvalAI. این پروژه هنوز سرویس HTTP یا production deployment نیست.
