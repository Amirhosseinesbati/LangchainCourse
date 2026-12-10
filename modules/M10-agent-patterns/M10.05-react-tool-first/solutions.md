# M10.05 | ReAct، اول‌ابزار و بازیابی ایجنتی

## پاسخ مرجع
مجموعهٔ سؤال و جواب را مشترک نگه دار. برچسب نتیجهٔ «بی‌شاهد» را با پاسخ اشتباه یکی نگیر.

## کنترل پایه
```python
assert [v[0] for v in forced]==[v[0] for v in conditional]==["سلام","هفت روز","abstain"]
assert sum(v[1] for v in forced)==3 and sum(v[1] for v in conditional)==2
```
