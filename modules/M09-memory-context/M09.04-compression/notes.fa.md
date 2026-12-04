# M09.04 | کوتاه‌سازی تاریخچه بدون حذف الزام مهم

## مسئله
اگر پیام اولیه یک محدودیت ضروری داشته باشد، حذف قدیمی‌ترین پیام‌ها چه ریسکی دارد؟

## مفهوم
برش ساده ارزان و شفاف است، ولی قید قدیمی را از دست می‌دهد. خلاصهٔ استخراجی می‌تواند واقعیت‌های تعیین‌شده را حفظ کند؛ خلاصه‌سازی مولد به سنجش حذف، تحریف و بازنویسی نیاز دارد. شمارش کاراکتر بودجهٔ توکن واقعی نیست.

## آزمایش
```python
history=[("constraint","سند خصوصی منتشر نشود"),("chat","سلام و وقت بخیر"),
         ("chat","درخواستم را ثبت کن"),("chat","نتیجه را بگو")]
def tail(messages,budget):
    out=[]
    for _,text in reversed(messages):
        if len(text)>budget: break
        out.append(text); budget-=len(text)
    return list(reversed(out))
def pack(messages,budget):
    constraints=list(dict.fromkeys(text for kind,text in messages if kind=="constraint"))
    needed=sum(map(len,constraints))
    if needed>budget: raise ValueError("constraints do not fit")
    return constraints+tail([m for m in messages if m[0]!="constraint"],budget-needed)

plain=tail(history,28)
with_facts=pack(history,28)

assert history[0][1] not in plain
assert history[0][1] in with_facts and sum(map(len,with_facts))<=28
try: pack(history,3)
except ValueError: pass
else: raise AssertionError("critical constraints silently lost")
print(plain,with_facts)
```

## تحلیل و معیار
اگر collected constraints بزرگ‌تر از بودجه شدند ValueError مطلوب است. اگر مدل توکن‌شمار دارد بعداً همین قرارداد را با توکن بازنویسی کن.

## تمرین
قید دوم را آن‌قدر طولانی کن که بودجه نرسد. سامانه باید شکست را اعلام کند، نه اینکه بی‌خبر قید را حذف کند.
