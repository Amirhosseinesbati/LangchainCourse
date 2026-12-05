# M09.07 | ارزیابی، حریم خصوصی و فراموشی

## راه‌حل
شرط دامنه را در همهٔ عملیات خواندن و نوشتن با کلید مرکب enforce کن. یک fixture مثبت نگه دار تا آزمون از سامانه‌ای که همه چیز را رد می‌کند عبور نکند.

نمونهٔ قابل اجرا و کنترل‌ها در نوت‌بوک:

```python
checks={"positive":before=="fa","scope":read("u2","language")=="ar",
        "unconfirmed":blocked,"erasure":read("u1","language") is None}
assert all(checks.values())
print(checks)
```
