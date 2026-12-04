# M08.01 | از تصمیم کسب‌وکار تا ماشین حالت

## مسئله
درخواست بازپرداخت نباید مستقیم از ثبت به پرداخت برود. چطور این قاعده را مدل کنیم؟

## مفهوم
حالت وضعیت فعلی است و یال حرکت مجاز. حلقهٔ اصلاح می‌تواند کاربردی باشد، ولی باید شرط خروج داشته باشد.

## آزمایش
```python
edges={"new":{"review"},"review":{"approved","rejected"},"approved":{"paid"},"rejected":set(),"paid":set()}
def transition(state, target):
    if target not in edges[state]: raise ValueError(f"{state} -> {target} is illegal")
    return target
state="new"
for target in ["review","approved","paid"]: state=transition(state,target)
assert state=="paid" and not edges[state]
try: transition("new","paid")
except ValueError: pass
else: raise AssertionError("invalid transition accepted")
print(state)
```

## بررسی نتیجه
برای پاسخ مرجع، assertهای نوت‌بوک را مرحله‌به‌مرحله بررسی کن. تغییر باید رفتار مرزی را عوض کند، نه اینکه assert را حذف کند.

## تمرین
یال رفع نقص را با بودجهٔ دو بار اصلاح اضافه کن؛ مسیر خروج را تست کن.
