# M10.06 | برنامه، اجرا و بازبرنامه‌ریزی

## پاسخ مرجع
حد بازبرنامه‌ریزی را مستقل از حد گام تعریف کن و پیام خروج را حفظ کن. نتیجهٔ «ناموفق» از تکرار ناخواسته امن‌تر است.

## کنترل پایه
```python
assert ok==("done",["reserve","backup_read","summary"],1)
assert no_retry==("stopped",["reserve"],0)
assert ok[1].count("reserve")==1
```
