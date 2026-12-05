# M08.02 | اولین StateGraph تایپ‌دار

## مسئله
چطور درخواست را امتیاز بدهیم و فقط موارد پرهزینه را به بررسی بفرستیم؟

## مفهوم
گره به‌روزرسانی بخشی از state را برمی‌گرداند. یال شرطی از خروجی تابع مسیر را انتخاب می‌کند. قرارداد TypedDict نوع‌ها را مستند می‌کند؛ اعتبارسنجی ورودی جداست.

## آزمایش
```python
from typing import TypedDict
from langgraph.graph import START, END, StateGraph
class Ticket(TypedDict, total=False):
    amount:int
    high_risk:bool
    result:str
graph=StateGraph(Ticket)
graph.add_node("classify",lambda s:{"high_risk":s["amount"]>=100})
graph.add_node("review",lambda s:{"result":"manual"})
graph.add_node("accept",lambda s:{"result":"automatic"})
graph.add_edge(START,"classify")
graph.add_conditional_edges("classify",lambda s:"review" if s["high_risk"] else "accept")
graph.add_edge("review",END)
graph.add_edge("accept",END)
app=graph.compile()
assert app.invoke({"amount":100})["result"]=="manual"
assert app.invoke({"amount":99})["result"]=="automatic"
print(app.invoke({"amount":100}))
```

## بررسی نتیجه
برای پاسخ مرجع، assertهای نوت‌بوک را مرحله‌به‌مرحله بررسی کن. تغییر باید رفتار مرزی را عوض کند، نه اینکه assert را حذف کند.

## تمرین
آستانه را به ۱۰۰ تغییر بده و حالت مرزی دقیقاً ۱۰۰ را تعریف و تست کن.
