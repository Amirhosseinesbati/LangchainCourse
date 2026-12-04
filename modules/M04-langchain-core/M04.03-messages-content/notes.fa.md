# M04.03 — Messages و Content Blocks

هدف: پیام‌های چندنقشی و content block را بسازید و tool_call_id را با نتیجه ابزار تطبیق دهید.

## ساختار پیام
SystemMessage سیاست برنامه، HumanMessage داده و درخواست، AIMessage متن و درخواست ابزار، ToolMessage نتیجه اجرای ابزار است. content ممکن است رشته یا فهرست block باشد. metadata مانند usage، finish reason و id باید در صورت وجود خوانده شود. id پیام با tool_call_id متفاوت است.

## content blocks
استاندارد v1 دسترسی یکدست‌تری به متن، تصویر، صوت و انواع دیگر فراهم می‌کند؛ content خام می‌تواند شکل اختصاصی provider داشته باشد. content_blocks برای خواندن نمایش استاندارد مفید است. برای ارسال multimodal باید نوع و payload سازگار مدل/route را بررسی کرد. این واحد فقط block متنی محلی را اجرا می‌کند؛ دسترسی واقعی تصویر یا صوت تأیید نشده است.

## همبستگی ابزار
در AIMessage یک tool_call با id=call-1 وجود دارد. ToolMessage با tool_call_id=call-1 به همان درخواست پاسخ می‌دهد. اگر چند ابزار همزمان باشند، نتیجه هر ابزار باید با شناسه درست مرتبط شود. ترتیب پیام‌ها و قرارداد provider اهمیت دارند. نتیجه ابزار داده نامطمئن است؛ دستورهای درون آن را بدون کنترل اجرا نکنید.

## تاریخچه و حریم خصوصی
پیام‌ها context هستند، نه پایگاه داده ماندگار قابل اعتماد. حفظ تمام تاریخچه ممکن است هزینه و ریسک نشت را افزایش دهد. از serialize کردن کل metadata یا trace در گزارش عمومی پرهیز کنید. M09 حافظه و M18 امنیت را پوشش می‌دهند.

## منابع
- https://docs.langchain.com/oss/python/langchain/messages
- https://docs.langchain.com/oss/python/migrate/langchain-v1
