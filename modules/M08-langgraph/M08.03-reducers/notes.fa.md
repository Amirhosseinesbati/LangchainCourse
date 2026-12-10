# M08.03 | ادغام نتیجهٔ گره‌های موازی

## مسئله
دو واحد بررسی نتیجه می‌دهند. چطور مطمئن شویم هیچ نتیجه‌ای گم نمی‌شود؟

## مفهوم
یک کانال بدون reducer برای overwrite است. ادغام چند update در یک superstep به reducer نیاز دارد. به ترتیب تکمیل شاخه‌ها تکیه نکن.

## آزمایش
```python
from operator import add
from typing import Annotated, TypedDict
from langgraph.graph import START, END, StateGraph
class State(TypedDict):
    checks:Annotated[list[str],add]
g=StateGraph(State)
g.add_node("policy",lambda s:{"checks":["policy"]})
g.add_node("billing",lambda s:{"checks":["billing"]})
for name in ["policy","billing"]:
    g.add_edge(START,name)
    g.add_edge(name,END)
app=g.compile()
assert sorted(app.invoke({"checks":[]})["checks"])==["billing","policy"]
print(app.invoke({"checks":[]})["checks"])
```

## بررسی نتیجه
برای پاسخ مرجع، assertهای نوت‌بوک را مرحله‌به‌مرحله بررسی کن. تغییر باید رفتار مرزی را عوض کند، نه اینکه assert را حذف کند.

## تمرین
نمونه را با حذف reducer اجرا کن و توضیح بده چرا نوشتن هم‌زمان مجاز نیست.
