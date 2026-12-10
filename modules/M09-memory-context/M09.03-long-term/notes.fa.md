# M09.03 | انواع حافظهٔ بلندمدت

## مسئله
«زبان من فارسی است»، «هفتهٔ قبل بازپرداخت شد» و «رویهٔ تأیید چیست؟» را یک جور ذخیره کنیم؟

## مفهوم
معنایی به واقعیت یا ترجیح اشاره دارد، رویدادی به اتفاق مشخص با منشأ و زمان، و رویه‌ای به نحوهٔ کار سیستم. رویهٔ مورد اعتماد را از تنظیمات سرویس بخوان؛ حافظهٔ کاربر جای policy اجرایی نیست.

## آزمایش
```python
from langgraph.store.memory import InMemoryStore
store=InMemoryStore()
store.put(("u1","semantic"),"language",{"value":"fa","source":"owner"})
store.put(("u1","episodic"),"refund-17",{"value":"approved","time":"2026-12-01"})
store.put(("trusted","procedural"),"refund",{"review_required":True})
def select(user,kind,key):
    namespace=("trusted",kind) if kind=="procedural" else (user,kind)
    item=store.get(namespace,key)
    return item.value if item else None

preferred=select("u1","semantic","language")
event=select("u1","episodic","refund-17")
procedure=select("u1","procedural","refund")

assert preferred["value"]=="fa" and event["value"]=="approved"
assert procedure["review_required"]
assert select("u2","semantic","language") is None
assert select("u1","semantic","refund-17") is None
print(preferred,event,procedure)
```

## تحلیل و معیار
با namespace مستقل برای هر نوع و هر کاربر بازیابی را تنگ کن. برای رویه از فضای جدا و مورد اعتماد استفاده کن.

## تمرین
یک ترجیح جدید ثبت کن و بررسی کن که دادهٔ رویدادی به جای ترجیح نمایش داده نشود.
