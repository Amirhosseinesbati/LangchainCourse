# M09.06 | انتخاب زمینه، واگذاری داده و بودجه

## مسئله
آیا باید تمام خاطرات مشتری را با هر پرسش فرستاد یا با شناسه فقط مورد مرتبط را بار کرد؟

## مفهوم
حافظهٔ بیرونی را با شناسه ارجاع بده و فقط دادهٔ مرتبط و مجاز را بیاور. بهای این کار وابستگی به کیفیت retrieval و تأخیر خواندن است. در این لاب بودجهٔ آموزشی شامل برچسب و متن است، نه توکن تکمیل مدل.

## آزمایش
```python
archive={"m1":("u1",{"زبان"},"فارسی"),"m2":("u1",{"قالب"},"پاسخ کوتاه"),
         "m3":("u2",{"زبان"},"عربی")}
def choose(owner, cue, limit):
    selected=[]
    for key,(scope,tags,value) in archive.items():
        if scope!=owner or cue not in tags: continue
        fragment=f"[{key}] {value}"
        if len(fragment)<=limit:
            selected.append(fragment)
            limit-=len(fragment)
    return selected

picked=choose("u1","زبان",10)
empty=choose("u1","بودجه",100)

assert picked==["[m1] فارسی"] and empty==[]
assert choose("u1","زبان",3)==[]
assert not any("m3" in text for text in picked)
print(picked)
```

## تحلیل و معیار
تعریف score می‌تواند به ابتدا واژه و بعد تاریخ متکی باشد، ولی فیلتر مجوز باید قبل از رتبه‌بندی اعمال شود.

## تمرین
سؤالِ بدون دادهٔ مرتبط بده و بررسی کن که زمینهٔ اضافی صرفاً برای پر کردن بودجه ارسال نشود.
