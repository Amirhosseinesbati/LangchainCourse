# M04.04 — Prompts، Parsers و Structured Output

هدف: یک pipeline قالب پیام تا JSON معتبر بسازید و parser محلی را از constrained decoding جدا کنید.

## قالب قابل استفاده مجدد
ChatPromptTemplate ساختار پیام و متغیرها را از داده هر فراخوانی جدا می‌کند. partial برای مقدار ثابت مثل دستور format استفاده می‌شود. از قالب غیرقابل اعتماد به عنوان کد اجرایی استفاده نکنید؛ ورودی را در متغیر داده قرار دهید. قالب تضمین امنیت نیست.

## Parser و schema
StrOutputParser متن خروجی را استخراج می‌کند؛ PydanticOutputParser قرارداد مدل Pydantic را برای format instructions و parsing فراهم می‌کند. در نمونه ما سخت‌گیری duplicate key با parse_ticket انجام می‌شود و سپس Ticket.model_validate اجرا می‌شود. تفاوت این مسیر با PydanticOutputParser مستقیم عمدی است: parser ممکن است JSON داخل markdown یا ناقص را تحمل کند، در حالی که قرارداد ما متن JSON دقیق می‌خواهد.

## Structured output مدل
with_structured_output برای مدل‌های سازگار ممکن است از JSON schema، function calling یا JSON mode استفاده کند. رفتار include_raw، parsing_error و method را برای نسخه و route بررسی کنید. Agent-level response_format موضوع M11 است. هیچ‌یک به معنای صحت دسته یا مجوز عمل نیست. آزمایش این واحد خروجی ساختگی را parse می‌کند؛ constrained decoding واقعی تست نشده است.

## قرارداد ورودی و خروجی
pipeline از dict شامل ticket به PromptValue، سپس AIMessage، سپس dict معتبر می‌رسد. این قراردادها را جدا تست کنید. اگر parse شکست خورد، آن را نتیجه معتبر تلقی نکنید؛ retry محدود و سیاست abstain داشته باشید.

## منابع
- https://reference.langchain.com/python/langchain-core/
- https://docs.langchain.com/oss/python/langchain/models
- https://docs.langchain.com/oss/python/integrations/chat/openai
