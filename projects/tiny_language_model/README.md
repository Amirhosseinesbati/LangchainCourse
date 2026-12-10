# Tiny Language Model Lab
پروژه M02: یک مدل زبانی آماری واقعی کوچک آموزش می‌دهیم، نه مدل تجاری، و perplexity را روی داده جدا محاسبه می‌کنیم. دو روش tokenization: واژه‌ای و BPE واقعی با کتابخانه Tokenizers.

## از داده تا تولید
corpus.json شامل ۱۲ جمله train، چهار dev و شش test تألیفی فارسی/انگلیسی است. شمارش گذار داخل هر جمله انجام می‌شود؛ بین پایان یک جمله و شروع دیگری گذار نمی‌سازیم. واژگان و tokenizer فقط با train ساخته می‌شوند. token ناشناخته به <unk> نگاشت می‌شود. احتمال P(b|a)=(C(a,b)+1)/(C(a)+|V|). برای ارزیابی، میانگین -ln احتمال توکن‌های بعدی را exponentiate می‌کنیم. توکن اول هر جمله در معیار وارد نمی‌شود. نمونه‌گیری با seed محلی انجام می‌شود.

```bash
python -m projects.tiny_language_model.solution --tokenizer word
python -m pip install -r environments/m02/requirements.in
python -m projects.tiny_language_model.solution --tokenizer bpe
```
PPL واژه‌ای و زیرواژه‌ای مستقیماً قابل رتبه‌بندی نیستند؛ واحد توکن متفاوت است. داده کوچک است و نرخ ناشناخته اهمیت دارد؛ بهبود PPL روی train دلیل تعمیم نیست.

## تمرین‌ها
starter.py را با corpus کوچک a b a b تکمیل کنید: برای زمینه a، با واژگان a,b,<unk>، احتمال b برابر ۳/۵ و احتمال هر یک از a و unknown برابر ۱/۵ است. جمع توزیع را تست کنید. سپس dev را بررسی کنید و پس از تثبیت روش روی test اندازه بگیرید. نمونه‌گیری را با seed متفاوت تکرار کنید. در توسعه اختیاری، top-p و دما از M02.07 و causal attention از M02.05 را جدا اضافه کنید؛ bigram به Transformer تبدیل نمی‌شود.

## ارزیابی (۱۰۰)
شمارش و split ۲۵، احتمال و smoothing ۲۵، NLL/PPL ۲۵، تولید و تحلیل محدودیت ۱۵، خوانایی و تست ۱۰. مدل شمارشی کامل است؛ آموزش Transformer یا DPO بخشی از این پروژه نیست.
