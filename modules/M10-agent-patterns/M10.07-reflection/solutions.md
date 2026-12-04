# M10.07 | بازبینی، Reflexion و اصلاح با معیار

## پاسخ مرجع
صرف داشتن [R1] به معنی Groundedness نیست؛ عدد یا عبارت را به محتوای مرجع وصل کن. حد بازبینی و نسخهٔ نمرهٔ پایه را ثبت کن.

## کنترل پایه
```python
assert [before,rubric(answer),used]==[1,2,1]
assert rubric(bad)==1
assert improve("مهلت هفت روز است",0)[2]==0
```
