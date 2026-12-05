# M08.07 | وقفه، ادامه و تکرار ایمن

## مسئله
پیش از نهایی کردن درخواست، چگونه تأیید انسان را بگیریم و با ادامهٔ کار دوباره اثر جانبی نسازیم؟

## مفهوم
interrupt اجرای گره را متوقف می‌کند؛ resume ممکن است بدنهٔ گره را از ابتدا اجرا کند. اثر جانبی نباید پیش از وقفه قرار بگیرد. کلید یکتای کسب‌وکاری از دوباره‌کاری هنگام retry جلوگیری می‌کند.

## آزمایش
```python
from typing import TypedDict
from langgraph.graph import START, END, StateGraph
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command
class S(TypedDict,total=False):
    ticket:str
    approved:bool
ledger=set()
def approve(s): return {"approved":bool(interrupt({"ticket":s["ticket"]}))}
def record(s):
    if s["approved"]: ledger.add(s["ticket"])  # local illustration; real ledger is durable
    return {}
g=StateGraph(S)
g.add_node("approve",approve)
g.add_node("record",record)
g.add_edge(START,"approve").add_edge("approve","record").add_edge("record",END)
app=g.compile(checkpointer=InMemorySaver())
cfg={"configurable":{"thread_id":"demo"}}
events=list(app.stream({"ticket":"R1"},cfg,stream_mode="updates"))
assert any("__interrupt__" in x for x in events) and not ledger
assert app.invoke(Command(resume=True),cfg)["approved"]
assert ledger=={"R1"}
assert len(list(app.get_state_history(cfg)))>=2
print(events)
```

## بررسی نتیجه
برای پاسخ مرجع، assertهای نوت‌بوک را مرحله‌به‌مرحله بررسی کن. تغییر باید رفتار مرزی را عوض کند، نه اینکه assert را حذف کند.

## تمرین
پیش از تأیید و بعد از آن، state و طول ledger را مقایسه کن؛ سپس مسیر رد را جدا تست کن.
