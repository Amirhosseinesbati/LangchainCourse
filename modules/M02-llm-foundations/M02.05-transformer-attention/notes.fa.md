# M02.05 — Transformer و Attention از پایه

هدف: QKᵀ، مقیاس، causal mask و ترکیب V را عددی پیاده کنید و با نمونه اختیاری PyTorch مقایسه کنید.

## معماری و ابعاد
اگر X با شکل T×d_model باشد، Q=XW_Q، K=XW_K، V=XW_V. هر head می‌تواند d_k و d_v داشته باشد. QKᵀ ماتریس T×T از امتیازهای query-key می‌دهد. تقسیم بر √d_k رشد مقیاس ضرب داخلی را مهار می‌کند. سپس softmax سطری وزن‌های ترکیب V را تولید می‌کند. Attention = softmax(QKᵀ/√d_k + M)V. M در جایگاه ممنوع -∞ و در جایگاه مجاز صفر است.

## مثال دستی
دو query و key یک‌بعدی [1],[1] و V=[2],[6]. در causal mask، توکن اول فقط خودش را می‌بیند؛ وزن [1,0] و خروجی 2. توکن دوم هر دو امتیاز برابر دارد؛ وزن [0.5,0.5] و خروجی 4. صفر کردن وزن آینده پس از softmax بدون نرمال‌سازی مجدد اشتباه است. mask قبل از softmax اعمال می‌شود.

## چند head و بلوک Transformer
چند head امکان projectionهای متفاوت و ترکیب ویژگی‌ها را می‌دهد. سپس concat و projection خروجی. بلوک Transformer همچنین residual، normalization و feed-forward دارد؛ ترتیب pre-norm/post-norm بسته به معماری است. معماری مقاله ۲۰۱۷ encoder-decoder بود؛ LLM decoder-only معمولاً causal self-attention دارد. positional encoding یا RoPE اطلاعات موقعیت را اضافه می‌کند. RoPE چرخش جفت مؤلفه‌های Q/K برای وابستگی نسبی است؛ این آزمایش آن را پیاده نمی‌کند.

## پیچیدگی و محدودیت
Attention متراکم در prefill برای T توکن امتیازهای O(T²) دارد؛ حافظه پیاده‌سازی‌های بهینه ممکن است کل ماتریس را ذخیره نکند. KV cache در decoding از محاسبه مجدد K/V قبلی جلوگیری می‌کند، اما هزینه حافظه دارد. attention weight به‌تنهایی توضیح علّی کامل تصمیم مدل نیست. مثال تک head بدون batch، projection، training و positional encoding است؛ kernel واقعی PyTorch جدا مقایسه می‌شود.

## تمرین عملی
مثال دقیق تک head با causal mask.

مقایسه اختیاری با PyTorch؛ نیازمند نصب جداگانه.

## جمع‌بندی
QKᵀ، مقیاس، causal mask و ترکیب V را عددی پیاده کنید و با نمونه اختیاری PyTorch مقایسه کنید.

منابع و وضعیت بررسی در references.md. این نسخه پیش‌نویس است، نه مجوز ضبط.
