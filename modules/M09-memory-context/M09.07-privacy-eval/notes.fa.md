# M09.07 | ارزیابی، حریم خصوصی و فراموشی

## مسئله
اگر داده قرار نیست ماندگار باشد، چه آزمونی ثابت می‌کند که دیگر در پاسخ دیده نمی‌شود؟

## مفهوم
ماتریس آزمون چهار حالت دارد: خواندن مجاز، تلاش برای خواندن خارج از دامنه، پیشنهاد تأییدنشده و دادهٔ حذف‌شده. حذف از store به‌تنهایی حذف خودکار نسخه‌های پشتیبان، لاگ و transcript نیست.

## آزمایش
```python
from langgraph.store.memory import InMemoryStore
store=InMemoryStore()
def save(user,key,value,confirmed):
    if not confirmed: return False
    store.put((user,"preferences"),key,{"value":value})
    return True
def read(user,key):
    item=store.get((user,"preferences"),key)
    return item.value["value"] if item else None

assert save("u1","language","fa",True)
assert save("u2","language","ar",True)
blocked=not save("u1","language","en",False)
before=read("u1","language")
store.delete(("u1","preferences"),"language")

checks={"positive":before=="fa","scope":read("u2","language")=="ar",
        "unconfirmed":blocked,"erasure":read("u1","language") is None}
assert all(checks.values())
print(checks)
```

## تحلیل و معیار
شرط دامنه را در همهٔ عملیات خواندن و نوشتن با کلید مرکب enforce کن. یک fixture مثبت نگه دار تا آزمون از سامانه‌ای که همه چیز را رد می‌کند عبور نکند.

## تمرین
یک ردیف با همان کلید و کاربر دیگر اضافه کن؛ حذف از کاربر اول نباید ردیف کاربر دوم را حذف کند.
