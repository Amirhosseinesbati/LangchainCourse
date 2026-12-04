# M05.03 — Tool Schema و ToolMessage

هدف: JSON ابزار ارسالی SDK و تطبیق tool_call_id را آزمایش کنید.

## Schema
properties، required و additionalProperties قرارداد ورودی‌اند. در strict mode مسیرهای سازگار، properties باید required باشند و additionalProperties=false؛ nullable برای فیلد اختیاری طبق محدودیت route. strict شدن خروجی نیاز به validation محلی را حذف نمی‌کند. bool در Python زیرنوع int است؛ در تعداد رزرو صریح رد شود.

## همبستگی
یک پاسخ مدل می‌تواند صفر، یک یا چند tool call داشته باشد. نتیجه هر فراخوانی با همان id متصل می‌شود، نه فقط نام ابزار. در streaming قطعات JSON را تا تکمیل فراخوانی جمع کنید. اجرای آرگومان ناقص خطرناک است. ChatOpenAI واقعی با MockTransport پاسخ tool call ساختگی دریافت می‌کند؛ ابزار خواندنی اجرا و ToolMessage ساخته می‌شود. هیچ ارتباط واقعی با سرور صورت نمی‌گیرد.

## خطا
آرگومان نامعتبر، ابزار ناشناخته و not_found وضعیت جدا دارند. مدل نباید با دیدن خطا خودکار عمل نوشتنی را تکرار کند. نتیجه مدل را با موفقیت واقعی ابزار یکسان ندانید.

[منابع و وضعیت بررسی](references.md)
