# M09.05 | به‌روزرسانی با نسخه و منشأ

## راه‌حل
کلید در نمونه به کاربر و ویژگی وابسته است. ورود با نسخهٔ قدیمی نباید تاریخچه یا مقدار جاری را عوض کند.

نمونهٔ قابل اجرا و کنترل‌ها در نوت‌بوک:

```python
assert original.version==1 and corrected.version==2
try: update("u1","tone","abrupt",1,by_owner=True)
except ValueError: pass
else: raise AssertionError("stale revision accepted")
assert data[("u1","tone")][-1]==corrected
print(data[("u1","tone")])
```
