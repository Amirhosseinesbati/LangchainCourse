# M08.06 | Checkpoint، Thread و Store

## مسئله
چطور وضعیت یک درخواست را نگه داریم بدون اینکه وارد سابقهٔ درخواست دیگر شود؟

## مفهوم
Checkpointer تاریخچهٔ state یک thread را نگه می‌دارد. Store دادهٔ کاربردی بین threadها را با namespace ذخیره می‌کند. InMemory نمونهٔ یادگیری است و با خاموش‌شدن فرایند از بین می‌رود.

## آزمایش
```python
from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore
from langgraph.graph import START, END, StateGraph
class S(TypedDict): count:int
g=StateGraph(S)
g.add_node("increment",lambda s:{"count":s["count"]+1})
g.add_edge(START,"increment").add_edge("increment",END)
store=InMemoryStore()
store.put(("team-a","policy"),"limit",{"value":100})
app=g.compile(checkpointer=InMemorySaver(),store=store)
a={"configurable":{"thread_id":"a-1"}}; b={"configurable":{"thread_id":"b-1"}}
app.invoke({"count":2},a);app.invoke({"count":8},b)
assert app.get_state(a).values["count"]==3
assert app.get_state(b).values["count"]==9
assert store.get(("team-a","policy"),"limit").value["value"]==100
assert store.get(("team-b","policy"),"limit") is None
print("separate states")
```

## بررسی نتیجه
برای پاسخ مرجع، assertهای نوت‌بوک را مرحله‌به‌مرحله بررسی کن. تغییر باید رفتار مرزی را عوض کند، نه اینکه assert را حذف کند.

## تمرین
یک thread دیگر برای همان تیم بساز و تفاوت دسترسی به Store و checkpoint را ثبت کن.
