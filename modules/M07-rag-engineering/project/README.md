# Persian Knowledge Engine — M07 Grounded RAG

پروژه ادامه M06 است؛ نوت‌بوک مستقل، پکیج RAG روی KnowledgeStore و CLI محلی.

[نوت‌بوک](notebooks/lab.ipynb) · [پیاده‌سازی پایدار](../../../projects/persian_knowledge_engine/rag.py)

از root پس از تنظیم محیط M06 و ingest داده‌های مجاز:

```powershell
python -m projects.persian_knowledge_engine.rag "مهلت مرجوعی کالا چقدر است؟" --tenant demo --mode hybrid
```

هر claim باید source_id و quote دقیق داشته باشد. نتیجه خالی generation را فراخوانی نمی‌کند. ارجاع نامعتبر به abstention می‌انجامد. این گیت عضویت و نقل‌قول را بررسی می‌کند، نه entailment. tenant از caller مورد اعتماد است؛ احراز هویت و RLS و deployment در ماژول‌های بعدی. محدودیت budget نویسه است؛ token budget واقعی و بررسی مدل در مرحله پذیرش لازم‌اند.

## معیار پذیرش

- اجرای retrieval و generation واقعی AvalAI + PostgreSQL با داده تألیفی و qrels مستقل.
- صحت scope، کنترل citation، امتناع، نسخه و locator.
- گزارش correctness و faithfulness انسانی، recall/MRR و latency/cost.
- مقایسه baseline و advanced strategies روی corpus و qrels ثابت؛ در این checkpoint فقط baseline hybrid در پکیج پایدار متصل است؛ سایر روش‌ها در درس‌ها مستقل‌اند.
- هیچ ادعای سرویس تجاری امن، معیار SOTA یا آماده ضبط وجود ندارد.

## خروجی قابل پیگیری

CLI اکنون answer و citations جدا برمی‌گرداند: source، locator، version و offset شروع/پایان نقل‌قول در متن استخراج‌شده section. هنگام امتناع هیچ citation غیرضروری منتشر نمی‌شود. این offset نسبت به متن استخراج‌شده است نه مختصات PDF. پاسخ پروژه تا پذیرش گیت معنایی به نقل دقیق محدود است. تست boundary روی PostgreSQL واقعی با fixture هندسی و generator test double اجرا می‌شود؛ جایگزین اجرای AvalAI یا بررسی entailment نیست.
