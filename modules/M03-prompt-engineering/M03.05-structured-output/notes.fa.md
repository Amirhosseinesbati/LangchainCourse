# M03.05 — Structured Output و Constrained Generation

هدف: تفاوت JSON معتبر، schema و قید تجاری را با آزمون‌های رد ورودی نشان دهید.

## چهار سطح اطمینان
متن آزاد، JSON نحوی، schema و قید دامنه چهار سطح متفاوت‌اند. JSON mode معمولاً شیء JSON معتبر هدف می‌گیرد ولی enum یا required را تضمین نمی‌کند. Structured Outputs با schema در مدل/route سازگار ساختار را محدود می‌کند؛ پاسخ ردشده، ناقص یا محدودیت schema ممکن است همچنان رخ دهد. schema-valid بودن مساوی صحت معنایی نیست.

## قرارداد مثال
category یکی از billing، technical، other و urgent دقیقاً Boolean است. هر دو required و فیلد اضافی ممنوع. parser آموزشی duplicate key را رد می‌کند تا ابهام خواننده ایجاد نشود؛ اندازه ورودی نیز محدود است. رشته "false" نباید با bool("false") تبدیل شود؛ نتیجه آن True است. policy تجاری تعیین فوریت هنوز مستقل است.

## مسیر AvalAI
در Responses از text.format و در Chat Completions از response_format برای مدل سازگار استفاده می‌شود. در strict schema زیرمجموعه پشتیبانی‌شده و refusal/incomplete را بررسی کنید. validation محلی را حتی با constrained decoding حفظ کنید؛ از retry نامحدود پرهیز کنید. Tool calling درخواست عمل است، نه صرفاً قالب پاسخ نهایی.

## سنجش
نرخ JSON معتبر، schema valid، صحت category و false urgent را جدا اندازه بگیرید. parser قطعی را با malformed، duplicate، extra و نوع اشتباه تست کنید. این درس API واقعی structured output را تأیید نکرده است.

## منابع
- https://docs.avalai.org/en/guides/structured-outputs
- https://docs.avalai.org/en/guides/function-calling
- https://docs.pydantic.dev/latest/concepts/models/
