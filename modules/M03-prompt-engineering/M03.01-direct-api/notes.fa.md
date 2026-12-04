# M03.01 — ارتباط مستقیم با API مدل‌ها

هدف: ساخت درخواست محدود و تشخیص تفاوت Chat Completions و Responses بدون افشای کلید.

## مسئله: مدل را قبل از Framework بشناسیم
یک SDK فقط قرارداد HTTP را به اشیای Python تبدیل می‌کند. API مدل از ورودی به خروجی احتمالی می‌رسد؛ وضعیت سفارش یا حقیقت بیرونی را تضمین نمی‌کند. اگر پاسخ HTTP موفق باشد ولی خروجی ناقص یا غیرقابل parse باشد، کاربرد ما هنوز شکست خورده است. سه لایه را جدا نگه دارید: transport، قرارداد پاسخ و منطق محصول.

## دو مسیر API
Chat Completions ورودی messages و خروجی choices[0].message.content دارد؛ پایان طبیعی متن، truncation و tool calls را با finish_reason تشخیص دهید. Responses ورودی input و instructions دارد، خروجی typed items و برای متن ساده output_text؛ وضعیت نهایی و incomplete_details را بررسی کنید. AvalAI در مستندات فعلی Responses را برای جریان‌های جدیدِ سازگار توصیه می‌کند؛ Chat Completions برای اتصال‌های موجود و مثال مقدماتی مناسب است. هیچ‌یک به معنی پشتیبانی همه مدل‌ها از همه پارامترها نیست.

## امنیت و هزینه
base_url در allowlist رسمی، کلید در محیط خصوصی، timeout=30، max_retries=0، سقف خروجی 120 و prompt کوتاه. از چاپ header و exception خام پرهیز کنید. قطع اتصال لزوماً به معنی عدم مصرف اعتبار نیست. کد تست زنده فقط یک درخواست ثابت و بدون داده خصوصی دارد. در notebook حالت زنده دو opt-in دارد. در اسکریپت مستقل، ورودی مخفی getpass و تأیید YES. این اسکریپت عمداً proxy محیطی و redirect را غیرفعال می‌کند؛ در شبکه نیازمند proxy ممکن است اجرا نشود.

## خطاها
401: اعتبارسنجی credential؛ 403: دسترسی؛ 429: محدودیت یا اعتبار؛ 5xx: خطای سرویس. این دسته‌بندی عمومی است و باید خطای واقعی AvalAI به‌صورت امن بررسی شود. 200 با finish_reason=length نتیجه کامل نیست. retry را از سیاست هزینه و idempotency جدا نکنید.

## تمرین
ابتدا fake transport را با همان شکل پاسخ اجرا کنید و یک پاسخ ناقص تزریق کنید. سپس فقط پس از نصب SDK و تعیین قابلیت مدل در حساب، smoke test را محلی اجرا کنید. هیچ خروجی واقعی در این نسخه اندازه‌گیری نشده است.

## منابع
- https://docs.avalai.org/en/libraries
- https://docs.avalai.org/en/api-reference/introduction
- https://docs.avalai.org/en/guides/deployment-checklist
