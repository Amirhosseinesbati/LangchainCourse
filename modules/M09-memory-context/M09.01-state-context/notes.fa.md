# M09.01 | زمینه، وضعیت و حافظه

## مسئله
دستیار پشتیبانی چطور زبان دلخواه مشتری را حفظ کند ولی یک شمارهٔ سفارش گذرا را به خاطرهٔ دائمی تبدیل نکند؟

## مفهوم
زمینه ورودی همین فراخوانی است. وضعیت اطلاعات یک اجرای قابل‌ادامه را نگه می‌دارد. حافظه داده‌ای است که بازیابی آن در آینده عمدی است. دوام وضعیت و دامنهٔ استفاده از آن دو تصمیم جدا هستند.

## آزمایش
```python
from dataclasses import dataclass
@dataclass(frozen=True)
class Request:
    customer:str
    order_id:str|None=None
preferences={"u1":{"language":"fa"}}
def context(question, request):
    preferred=preferences.get(request.customer,{}).get("language","en")
    return {"question":question,"language":preferred,"order_id":request.order_id}

one=Request("u1","O-17")
two=Request("u1")
first=context("پیگیری سفارش",one)
second=context("شرایط بازگشت",two)

assert first["order_id"]=="O-17"
assert second["order_id"] is None and second["language"]=="fa"
assert "O-17" not in repr(preferences)
assert context("refund?",Request("u2"))["language"]=="en"
print(first,second)
```

## تحلیل و معیار
شمارهٔ سفارش را در state هر درخواست نگه دار؛ درخواست دوم باید بتواند همان زبان را بدون شمارهٔ درخواست اول بازیابی کند.

## تمرین
حالت وجود دو درخواست هم‌زمان برای یک مشتری را به آزمایش اضافه کن.
