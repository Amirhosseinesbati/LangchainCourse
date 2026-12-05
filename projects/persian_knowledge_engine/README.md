# Persian Knowledge Engine — persistent reference project

پروژه اجرایی مکمل نوت‌بوک M06، بدون generation. مسیر آموزش: parse فایل واقعی → قطعه با locator و offset → embedding واقعی AvalAI → PostgreSQL پایدار → BM25 / dense / RRF → evidence.

## اجرا (Python 3.12، محیط M06)

ابتدا طبق [راهنمای محیط](../../environments/m06/README.md) سرویس pgvector و .env خصوصی را تنظیم کنید. M06_EMBEDDING_MODEL و M06_EMBEDDING_DIM باید با مدل واقعی سازگار باشند. دستور ingest و dense/hybrid هزینه API دارند.

```powershell
python -m projects.persian_knowledge_engine init
python -m projects.persian_knowledge_engine ingest projects/persian_knowledge_engine/data/returns.txt --tenant demo --source returns --version 1
python -m projects.persian_knowledge_engine ingest projects/persian_knowledge_engine/data/warranty.txt --tenant demo --source warranty --version 1
python -m projects.persian_knowledge_engine search "مهلت پس دادن کالا" --tenant demo --mode hybrid
python -m projects.persian_knowledge_engine delete --tenant demo --source returns --version 2
```

جداول پایدار sources/chunks/config در schema اختصاصی ایجاد می‌شوند. اجرای مجدد نسخه و محتوای یکسان skip می‌شود؛ نسخه قدیمی یا همان نسخه با محتوای متفاوت conflict است. حذف tombstone نگه می‌دارد. قفل تراکنشی advisory به ازای tenant/source نویسندگان این کتابخانه را سری می‌کند. در خطای embedding یا insert، تراکنش برمی‌گردد. تغییر مدل نیاز به schema جدید دارد. متن خالی PDF برای OCR review رد می‌شود، نه اینکه بی‌صدا حذف شود.

## محدودیت‌های صریح
این پکیج ابزار محلی مورد اعتماد است، نه سرویس چندمستاجری امن اینترنتی. tenant و internal باید در سرویس واقعی از principal احراز هویت‌شده استخراج شوند؛ RLS، احراز هویت، کنترل quota، sandbox parser و migration عملیاتی هنوز وجود ندارند. برای سادگی BM25 روی داده مجاز در حافظه و dense به صورت exact SQL است؛ ANN در درس M06.06 جدا سنجیده می‌شود. در ingest قفل هنگام API نگه داشته می‌شود؛ staging/outbox برای بار بالا لازم است. PDFهای اسکن‌شده نیاز به خروجی OCR بازبینی‌شده دارند. داده‌ها آموزشی و نه سیاست واقعی هستند. fixtureهای تست SQL فقط هندسی‌اند، نه خروجی مدل یا benchmark معنا.

## ارزیابی
`qrels.json` شامل ۳۰ پرسش تألیفی و مرجع source است؛ split dev/test جداست. `python -m projects.persian_knowledge_engine.evaluate --tenant demo --split test` پس از ingest همه فایل‌های corpus اجرا می‌شود. برای نتیجه فارسی واقعی باید API و داده مستقل اجرا و گزارش ثبت شود؛ هیچ نمره از پیش تعیین نشده است.
