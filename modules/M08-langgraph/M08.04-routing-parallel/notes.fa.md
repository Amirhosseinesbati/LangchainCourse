# M08.04 | شاخه‌بندی پویا با Send و Command

## مسئله
تعداد اسناد درخواست در زمان اجرا معلوم می‌شود. چطور کار را تقسیم کنیم و تعداد شاخه‌ها را محدود نگه داریم؟

## مفهوم
Send state ویژهٔ هر worker را تعیین می‌کند. Command به‌روزرسانی و مسیر بعدی را یکجا مشخص می‌کند. یال ثابت و Commandهای هم‌زمان می‌توانند هر دو اجرا شوند؛ ناخواسته ترکیبشان نکن.

## آزمایش
```python
from operator import add
from typing import Annotated, TypedDict, Literal
from langgraph.graph import START, END, StateGraph
from langgraph.types import Send, Command
class State(TypedDict,total=False):
    documents:list[str]
    checked:Annotated[list[str],add]
    accepted:bool
class Task(TypedDict):
    item:str
def select(s): return [Send("worker",{"item":x}) for x in s["documents"][:3]] or "summarize"
def worker(task:Task): return {"checked":[task["item"].upper()]}
def summarize(s:State)->Command[Literal["__end__"]]:
    return Command(update={"accepted":bool(s.get("checked"))},goto=END)
g=StateGraph(State)
g.add_node("worker",worker)
g.add_node("summarize",summarize)
g.add_conditional_edges(START,select,["worker","summarize"])
g.add_edge("worker","summarize")
app=g.compile()
assert sorted(app.invoke({"documents":["a","b","c","d"],"checked":[]})["checked"])==["A","B","C"]
assert not app.invoke({"documents":[],"checked":[]})["accepted"]
print("bounded fan-out passed")
```

## بررسی نتیجه
برای پاسخ مرجع، assertهای نوت‌بوک را مرحله‌به‌مرحله بررسی کن. تغییر باید رفتار مرزی را عوض کند، نه اینکه assert را حذف کند.

## تمرین
فهرست خالی و فهرستی با چهار سند بده؛ روشن کن کدام اسناد به علت بودجه اجرا نشده‌اند.
