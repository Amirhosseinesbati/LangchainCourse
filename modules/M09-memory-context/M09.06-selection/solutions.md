# M09.06 | انتخاب زمینه، واگذاری داده و بودجه

## راه‌حل
تعریف score می‌تواند به ابتدا واژه و بعد تاریخ متکی باشد، ولی فیلتر مجوز باید قبل از رتبه‌بندی اعمال شود.

نمونهٔ قابل اجرا و کنترل‌ها در نوت‌بوک:

```python
assert picked==["[m1] فارسی"] and empty==[]
assert choose("u1","زبان",3)==[]
assert not any("m3" in text for text in picked)
print(picked)
```
