# M09.01 | زمینه، وضعیت و حافظه

## راه‌حل
شمارهٔ سفارش را در state هر درخواست نگه دار؛ درخواست دوم باید بتواند همان زبان را بدون شمارهٔ درخواست اول بازیابی کند.

نمونهٔ قابل اجرا و کنترل‌ها در نوت‌بوک:

```python
assert first["order_id"]=="O-17"
assert second["order_id"] is None and second["language"]=="fa"
assert "O-17" not in repr(preferences)
assert context("refund?",Request("u2"))["language"]=="en"
print(first,second)
```
