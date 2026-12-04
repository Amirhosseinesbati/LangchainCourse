# M08.05 | Superstep و مقایسهٔ Graph API با Functional API

## مسئله
یک جریان محاسبه و تصمیم را چه وقت به تابع و چه وقت به StateGraph بنویسیم؟

## مفهوم
در Graph API به‌روزرسانی‌ها در مرز superstep برای گره‌های بعدی قابل مشاهده‌اند. Functional API ترتیب را با الگوی معمول تابع و future ابراز می‌کند. برابری خروجی یعنی برابری مدل اجرا نیست.

## آزمایش
```python
from typing import TypedDict
from langgraph.func import entrypoint, task
from langgraph.graph import START, END, StateGraph
@task
def fee(amount): return amount+5
@entrypoint()
def functional(amount): return fee(amount).result()>=100
class State(TypedDict,total=False):
    amount:int
    total:int
    review:bool
g=StateGraph(State)
g.add_node("fee",lambda s:{"total":s["amount"]+5})
g.add_node("decision",lambda s:{"review":s["total"]>=100})
g.add_edge(START,"fee").add_edge("fee","decision").add_edge("decision",END)
app=g.compile()
for amount in (90,95,120):
    assert functional.invoke(amount)==app.invoke({"amount":amount})["review"]
print(list(app.stream({"amount":95},stream_mode="updates")))
```

## بررسی نتیجه
برای پاسخ مرجع، assertهای نوت‌بوک را مرحله‌به‌مرحله بررسی کن. تغییر باید رفتار مرزی را عوض کند، نه اینکه assert را حذف کند.

## تمرین
شکل stream گراف را ثبت کن و با خط زمانی call و result در نسخهٔ تابعی مقایسه کن.
