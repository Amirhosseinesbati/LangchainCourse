# M10.04 | حلقهٔ تصمیم و عمل از پایه

## پاسخ مرجع
عمل را با allowlist مقایسه کن. برای مسیر نامعتبر خروج مشخص برگردان؛ دورزدن حد با retry پنهان درست نیست.

## کنترل پایه
```python
assert done==("done",["هفت روز"])
assert stuck==("budget",["هفت روز"]*3)
assert blocked==("blocked",[])
assert loop(lambda x:"lookup",0)==("budget",[])
```
