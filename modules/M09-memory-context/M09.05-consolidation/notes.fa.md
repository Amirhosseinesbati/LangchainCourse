# M09.05 | به‌روزرسانی با نسخه و منشأ

## مسئله
وقتی مشتری ترجیحش را تصحیح می‌کند، با یک پیشنهاد متناقض یا دیررس چه کنیم؟

## مفهوم
آخرین پیام زمانی لزوماً معتبرترین داده نیست. اصلاح باید از مسیر قابل‌اعتماد برسد و نسخهٔ مورد انتظار را اعلام کند. منشأ و نسخه برای توضیح انتخاب و یافتن تغییر لازم‌اند.

## آزمایش
```python
from dataclasses import dataclass
@dataclass(frozen=True)
class Record:
    version:int
    value:str
    source:str
data={}
def update(user,key,value,expected,*,by_owner):
    if not by_owner: raise PermissionError("confirmation required")
    revisions=data.setdefault((user,key),[])
    if len(revisions)!=expected: raise ValueError("stale revision")
    record=Record(expected+1,value,"owner_confirmation")
    revisions.append(record)
    return record

original=update("u1","tone","formal",0,by_owner=True)
corrected=update("u1","tone","friendly",1,by_owner=True)

assert original.version==1 and corrected.version==2
try: update("u1","tone","abrupt",1,by_owner=True)
except ValueError: pass
else: raise AssertionError("stale revision accepted")
assert data[("u1","tone")][-1]==corrected
print(data[("u1","tone")])
```

## تحلیل و معیار
کلید در نمونه به کاربر و ویژگی وابسته است. ورود با نسخهٔ قدیمی نباید تاریخچه یا مقدار جاری را عوض کند.

## تمرین
دو اصلاح هم‌زمان با نسخهٔ ۱ بساز؛ بعد از پذیرش اول، دومی باید تعارض بگیرد.
