# مهندسی پایگاه برداری و ANN

## هدف درس

exact و ANN را روی FAISS، Qdrant و PostgreSQL مقایسه و PGVectorStore جدید را واقعاً راه‌اندازی کنید. این درس بخشی از مرحله آماده‌سازی دانش پیش از تولید پاسخ است. متن منبع و منشأ هر نتیجه را جدا از نمایش جست‌وجو حفظ می‌کنیم.

## Library، database و index

FAISS کتابخانه ایندکس و جست‌وجو است، Qdrant موتور برداری مستقل و pgvector افزونه PostgreSQL است. نوع ایندکس را جدا از محصول انتخاب کنید. pgvector امکان ترکیب SQL، تراکنش و metadata با بردار را می‌دهد. برای پروژه اصلی PostgreSQL مسیر persistence است.

## HNSW و IVF

HNSW گراف همسایگی چندلایه است؛ ef_search بزرگ‌تر معمولاً recall و latency را افزایش می‌دهد. IVF فضا را به خوشه‌ها تقسیم و زیرمجموعه‌ای از lists را جست‌وجو می‌کند؛ probes و کیفیت training مهم‌اند. Exact oracle برای ANN recall لازم است.

## Benchmark معتبر

داده seeded عددی برای عملکرد الگوریتم است و نماینده کیفیت semantic نیست. واحد سنجش Recall@k اشتراک شناسه‌های ANN با exact تقسیم بر k است، نه relevance انسانی. زمان ساخت، query latency و تعداد داده را ثبت کنید؛ warmup و repeated runs در محیط ثابت لازم است.

## PostgreSQL و API جدید

کتاب از PGVector قدیمی استفاده می‌کند؛ پروژه upstream از نسخه 0.0.14 آن را deprecated کرده است. PGEngine و PGVectorStore مسیر جدیدند. پورت میزبان 5433 در آزمایش قبلی کاربر، پورت داخل container 5432 است؛ این دو را اشتباه نگیرید. از table اختصاصی و credentials محیطی استفاده کنید.

## فیلتر و ایندکس

pgvector operator <=> فاصله cosine است؛ index باید operator class سازگار داشته باشد. SQL EXPLAIN ANALYZE نشان می‌دهد planner واقعاً چه مسیری رفته است. فیلتر metadata ممکن است recall ANN را تغییر دهد؛ overfetch یا iterative scan با آزمون و نسخه مناسب بررسی شود. داده آموزشی کوچک برای نتیجه‌گیری مقیاس کافی نیست.

## آزمایش عملی گام‌به‌گام

### ۱. oracle و داده عددی بازتولیدپذیر

### ۲. اندازه‌گیری مستقل از سرویس

### ۳. FAISS واقعی: Flat، HNSW و IVF
بسته faiss-cpu در محیط M06 نصب شود.

### ۴. Qdrant واقعی در local mode (نه benchmark سرور)

### ۵. PostgreSQL و pgvector واقعی
ابتدا سرور آزمایش با extension vector و M06_PG_DSN را تنظیم کنید. جدول TEMP در همین connection است.

### ۶. API فعلی LangChain + embedding واقعی
نیاز به AvalAI و PostgreSQL آزمایش. جدول نام یکتا دارد و پس از اجرا حذف می‌شود.

نوت‌بوک مستقل کنار جزوه، هر مرحله را با داده و کد واقعی قابل اجرا می‌کند. خروجی‌ فرضی مدل گزارش نشده است. سلول‌های پولی و محیط‌های خارجی را طبق راهنمای نصب اجرا و نتیجه واقعی ثبت کنید.

## مرور و کاربرد

1. efSearch را در FAISS تغییر دهید و recall و latency را با exact مقایسه کنید.
2. Qdrant local را با PostgreSQL مقایسه کنید؛ محدودیت local mode را توضیح دهید.
3. روی جدول موقت pgvector، EXPLAIN را قبل و بعد از index ثبت و recall را حساب کنید.

## معیار پذیرش

- پارامتر را به صورت sweep با چند query و seed ثابت تغییر دهید؛ سرعت بهتر بدون سنجش recall کافی نیست.
- local Qdrant برای API و فیلتر مفید است، اما نماینده معماری server/distributed و HNSW واقعی نیست.
- ممکن است planner در dataset کوچک seq scan انتخاب کند؛ forced index یک آزمایش کنترل‌شده است نه توصیه production.

برای نتیجه‌گیری production باید داده مستقل، هزینه، latency، کیفیت و خطاها ثبت شوند. این پیش‌نویس هنوز Freeze نشده است.
