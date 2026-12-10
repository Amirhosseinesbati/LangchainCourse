# M09.04 | کوتاه‌سازی تاریخچه بدون حذف الزام مهم

## راه‌حل
اگر collected constraints بزرگ‌تر از بودجه شدند ValueError مطلوب است. اگر مدل توکن‌شمار دارد بعداً همین قرارداد را با توکن بازنویسی کن.

نمونهٔ قابل اجرا و کنترل‌ها در نوت‌بوک:

```python
assert history[0][1] not in plain
assert history[0][1] in with_facts and sum(map(len,with_facts))<=28
try: pack(history,3)
except ValueError: pass
else: raise AssertionError("critical constraints silently lost")
print(plain,with_facts)
```
