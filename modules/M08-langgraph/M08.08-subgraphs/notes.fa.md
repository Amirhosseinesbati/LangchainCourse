# M08.08 | Subgraph و مهاجرت دادهٔ وضعیت

## مسئله
چطور پیاده‌سازی داخلی بازبینی را عوض کنیم بدون اینکه وضعیت نسخهٔ قبلی از کار بیفتد؟

## مفهوم
زیرگراف می‌تواند قرارداد داخلی مستقل داشته باشد؛ گرهٔ سازگارکننده فقط فیلدهای مجاز را رد می‌کند. مهاجرت state را با fixture نسخهٔ قدیمی بسنج و replay روی checkpoint را جدا بررسی کن.

## آزمایش
```python
from typing import TypedDict
from langgraph.graph import START, END, StateGraph
class Private(TypedDict,total=False):
    cents:int
    tier:str
class Public(TypedDict,total=False):
    cents:int
    amount:int
    schema_version:int
    decision:str
sub=StateGraph(Private)
sub.add_node("score",lambda s:{"tier":"review" if s["cents"]>=10000 else "auto"})
sub.add_edge(START,"score").add_edge("score",END)
child=sub.compile()
def migrate(s):
    version=s.get("schema_version",1)
    if version==1: return {"cents":s["amount"]*100,"schema_version":2}
    if version!=2: raise ValueError("unsupported schema")
    return {}
def call_child(s): return {"decision":child.invoke({"cents":s["cents"]})["tier"]}
parent=StateGraph(Public)
parent.add_node("migrate",migrate)
parent.add_node("check",call_child)
parent.add_edge(START,"migrate").add_edge("migrate","check").add_edge("check",END)
app=parent.compile()
v1=app.invoke({"amount":100})
v2=app.invoke({"cents":10000,"schema_version":2})
assert v1["decision"]==v2["decision"]=="review" and "tier" not in v1
print(v1)
```

## بررسی نتیجه
برای پاسخ مرجع، assertهای نوت‌بوک را مرحله‌به‌مرحله بررسی کن. تغییر باید رفتار مرزی را عوض کند، نه اینکه assert را حذف کند.

## تمرین
یک فیلد جدید اضافه کن و ثابت کن fixture نسخهٔ قبلی به‌درستی به نسخهٔ تازه تبدیل می‌شود.
