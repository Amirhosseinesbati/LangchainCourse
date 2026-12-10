# مهندسی Incremental Indexing

## هدف درس

همگام‌سازی تکرارپذیر منبع، نسخه و رکوردهای ایندکس با update/delete ایمن و PostgreSQL transactional بسازید. این درس بخشی از مرحله آماده‌سازی دانش پیش از تولید پاسخ است. متن منبع و منشأ هر نتیجه را جدا از نمایش جست‌وجو حفظ می‌کنیم.

## هزینه و stale data

هر اجرای کامل embedding هزینه دارد و ممکن است رکورد تکراری ایجاد کند. منبع، نسخه، hash قطعه و fingerprint مدل باید جدا ثبت شوند. تغییر metadata که بر جست‌وجو یا ACL اثر دارد هم تغییر واقعی محسوب می‌شود.

## Diff قبل از write

snapshot کامل را با state موجود مقایسه کنید. insert برای کلید جدید، update برای fingerprint متفاوت، skip برای بدون تغییر و delete برای کلید حذف‌شده. برای batch ناقص فقط sourceهای مشخص را update کنید؛ نبود یک سند در batch ناقص به معنی حذف نیست.

## Idempotency

اجرای دوباره snapshot یکسان نباید write اضافی داشته باشد. شناسه پایدار و unique constraint از تکرار جلوگیری می‌کنند. نگه داشتن ACL و نسخه در fingerprint اهمیت دارد. در پروژه واقعی content-addressed embedding cache می‌تواند بین منابع مشابه reuse کند، اما مجوز نباید اشتباه ادغام شود.

## Transaction و concurrency

Embedding خارجی را پیش از transaction کوتاه آماده کنید؛ transaction برای هماهنگی رکوردها لازم است. نسخه منبع یا lock برای جلوگیری از overwrite همزمان استفاده شود. failure باید rollback شود. این نمونه یک writer دارد؛ concurrency چندنویسنده نیاز به کنترل اضافه دارد.

## RecordManager و cleanup

کتاب API index و RecordManager با cleanup incremental/full را آموزش می‌دهد. incremental داده قدیمی همان source را پاک می‌کند؛ full حذف global براساس snapshot کامل انجام می‌دهد. مسیر مستقل SQL در درس، semantics همین مسئله را آشکار می‌کند. حذف بدون scope و نبود snapshot کامل خطرناک است.

## آزمایش عملی گام‌به‌گام

### ۱. snapshot و hash پایدار

### ۲. plan بدون side effect

### ۳. invariants

### ۴. PostgreSQL واقعی؛ atomic write و rollback
جدول TEMP فقط در connection آزمایش است. این مرحله lifecycle رکورد را نشان می‌دهد، نه اجرای API embedding.

### ۵. اتصال embedding به lifecycle
آزمایش پولی؛ فقط رکوردهای changed باید به API بروند.

نوت‌بوک مستقل کنار جزوه، هر مرحله را با داده و کد واقعی قابل اجرا می‌کند. خروجی‌ فرضی مدل گزارش نشده است. سلول‌های پولی و محیط‌های خارجی را طبق راهنمای نصب اجرا و نتیجه واقعی ثبت کنید.

## مرور و کاربرد

1. متن یک سند را بدون تغییر شناسه عوض کنید و برنامه write را بررسی کنید.
2. یک batch ناقص بفرستید و نشان دهید رکورد unrelated حذف نمی‌شود.
3. داخل تراکنش خطا ایجاد کنید و ثابت کنید state قبلی باقی است.

## معیار پذیرش

- fingerprint جدید باید update ایجاد کند؛ اجرای مجدد skip است.
- full=False حذف را غیرفعال می‌کند؛ برای incremental source-specific در production scope صریح لازم است.
- در savepoint خطا را ایجاد و بعد از rollback تعداد و محتوا را بررسی کنید.

برای نتیجه‌گیری production باید داده مستقل، هزینه، latency، کیفیت و خطاها ثبت شوند. این پیش‌نویس هنوز Freeze نشده است.
