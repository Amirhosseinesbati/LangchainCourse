# M04.02 — Chat Models و init_chat_model

هدف: مدل را با رابط مشترک بسازید و یک درخواست SDK به مسیر AvalAI را با mock HTTP اعتبارسنجی کنید.

## رابط مدل
Chat model پیام یا PromptValue را می‌پذیرد و AIMessage برمی‌گرداند. رابط LLM completion کلاسیک رشته برمی‌گرداند. تفاوت شکل داده برای ابزار، metadata و multi-turn مهم است. init_chat_model factory بر اساس provider integration مدل می‌سازد؛ در دوره model_provider=openai به معنی شکل adapter است، نه انتخاب ارائه‌دهنده واقعی؛ base_url صریح AvalAI مقصد را تعیین می‌کند.

## انتخاب قابلیت
مدل alias، timeout، retries، سقف خروجی و route را صریح ثبت کنید. max_tokens در ChatOpenAI به قرارداد max_completion_tokens تبدیل می‌شود؛ همه مدل‌ها و endpointها الزاماً این پارامتر را نمی‌پذیرند. use_responses_api=False در آزمایش مقدماتی برای تثبیت مسیر Chat Completions است. Responses در مسیر تکمیلی پس از تست قابلیت جدا بررسی خواهد شد. ChatOpenAI ممکن است metadata اختصاصی ارائه‌دهنده را حفظ نکند.

## Mock transport
httpx.MockTransport درخواست SDK واقعی را در حافظه intercept می‌کند. مسیر /v1/chat/completions، model و سقف توکن را assert می‌کنیم و یک JSON ساختگی سازگار با پاسخ برمی‌گردانیم. هیچ DNS، کلید واقعی یا هزینه مدل وجود ندارد. این آزمایش serialization و parsing را بررسی می‌کند اما دسترسی حساب، latency، نرخ، صحت پاسخ مدل یا سازگاری سرور AvalAI را اثبات نمی‌کند.

## اجرای زنده
از shared/avalai.py و تنظیمات خصوصی استفاده شود. برای smoke محدود، مسیر M03 را اجرا کنید. در نسخه نهایی factory زنده باید transport امن، tracing خاموش، سقف هزینه و قابلیت مدل را بررسی کند. از init_chat_model بدون base_url صریح برای فراخوانی واقعی استفاده نکنید.

## منابع
- https://docs.langchain.com/oss/python/langchain/models
- https://docs.langchain.com/oss/python/integrations/chat/openai
- https://docs.avalai.org/en/libraries
