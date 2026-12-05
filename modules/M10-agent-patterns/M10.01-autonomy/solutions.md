# M10.01 | اختیار و قابلیت اتکا

## پاسخ مرجع
ساعت کاری پاسخ مستقیم است؛ یک منبع مشخص نیازمند workflow است؛ وابستگی به تعداد نامعلومِ شواهد به agent با حد گام نیاز دارد. افزایش اختیار خودبه‌خود کیفیت را بیشتر نمی‌کند.

## کنترل پایه
```python
assert chosen["opening_hours"]=="direct"
assert chosen["published_refund_policy"]=="workflow"
assert chosen["unknown_evidence_plan"]=="bounded_agent"
```
