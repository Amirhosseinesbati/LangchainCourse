# M07.07 — راهنمای مدرس

مسئله: شواهد را در budget مشخص انتخاب و compression قابل استناد، citation validation و abstention طراحی کنید.

## Context budget

محدودیت context شامل system، تاریخچه، پرسش، evidence و خروجی است. بودجه نویسه در نمونه محلی proxy است؛ tokenizer واقعی مدل برای token budget لازم است. قطعه‌ای که نصف می‌شود ممکن است معنا یا negation از دست بدهد.

از دانشجو بخواهید یک نمونه شکست، تفاوت فرض و مشاهده و معیار اندازه‌گیری را بیان کند.

## Compression

extractive compression جمله یا span اصلی را نگه می‌دارد و قابل بازبینی است. abstractive compression خلاصه تولید می‌کند و ممکن است اطلاعات را تغییر دهد. summary نباید جای شاهد خام را بگیرد؛ source و offset حفظ شوند.

از دانشجو بخواهید یک نمونه شکست، تفاوت فرض و مشاهده و معیار اندازه‌گیری را بیان کند.

## Citations

شناسه سند، نسخه، locator و quote دقیق به بازبینی کمک می‌کنند. پس از generation، schema و membership و substring بررسی می‌شوند. این آزمون‌ها entailment را ثابت نمی‌کنند؛ claim-level annotation جدا لازم است.

از دانشجو بخواهید یک نمونه شکست، تفاوت فرض و مشاهده و معیار اندازه‌گیری را بیان کند.

## Abstention

در absence، conflict، یا ناکافی بودن evidence مدل باید امکان abstain داشته باشد. coverage/accuracy و نرخ امتناع را روی answerable/unanswerable جدا اندازه بگیرید. threshold similarity جهانی نیست و بر اساس dev تنظیم می‌شود.

از دانشجو بخواهید یک نمونه شکست، تفاوت فرض و مشاهده و معیار اندازه‌گیری را بیان کند.

## کنترل کلاس

- از داده داخل نوت‌بوک استفاده کنید و خروجی‌های واقعی را ثبت کنید.
- کلید خصوصی را فقط در محیط محلی وارد کنید. قبل از اجرای پولی model capability و هزینه را بررسی کنید.
- هیچ fixture یا بردار دستی را خروجی مدل واقعی معرفی نکنید.
- مقایسه روش‌ها با corpus و qrels ثابت؛ ادعای SOTA فقط با benchmark معتبر.
- بازبینی انسانی claimها، source و کیفیت PDF/PPTX پیش از ضبط.
