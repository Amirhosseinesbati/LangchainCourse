# Persian Knowledge Engine — M06

پیش‌نویس پروژه یکپارچه ماژول، بدون generation. نوت‌بوک مستقل شامل BM25 و RRF واقعی، داده دوزبانه تألیفی، metadata و ACL، dense واقعی AvalAI روی pgvector، تغییر نسخه و حذف scoped است.

[اجرای پروژه](notebooks/lab.ipynb)

## معیار پذیرش

- جست‌وجوی واژگانی، dense و hybrid با qrels و گزارش کیفیت مستقل.
- هیچ سند tenant B یا ACL داخلی در نتیجه public tenant A نباشد.
- update/delete با حفظ provenance و version در PostgreSQL واقعی تأیید شود.
- استفاده مجدد در M07 با ورودی query و خروجی ranked evidence؛ بدون LLM generation در M06.

این آزمایش در جدول موقت اجرا می‌شود و deployment یا migration production نیست. corpus بزرگ، parsing فایل در pipeline پروژه، schema پایدار، test concurrency، و ارزیابی فارسی واقعی از گیت‌های باقی‌مانده‌اند. اجراهای خارجی و review مدرس هنوز ثبت نشده‌اند.

## نسخه اجرایی پایدار

[Persian Knowledge Engine — پکیج پروژه](../../../projects/persian_knowledge_engine/README.md): ingestion واقعی TXT/MD/CSV/PDF، ذخیره دائمی PostgreSQL، BM25/dense/RRF، کنترل نسخه و tombstone، قفل scoped و مجموعه ۳۰ پرسش برچسب‌دار. نوت‌بوک قبلی مستقل و محفوظ است. تست واقعی PostgreSQL و اجرای مدل واقعی جدا ارزیابی می‌شوند. این پکیج محلی آموزشی است و نه API production چندمستاجری.
