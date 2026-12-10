# M09.02 | حافظهٔ کوتاه‌مدت و جداسازی گفتگو

## مسئله
چطور در گفت‌وگوی یک مشتری نوبت دوم را به نوبت اول وصل کنیم، بدون اینکه پیام‌های شخص دیگری وارد آن شوند؟

## مفهوم
در LangGraph بخشی از state مثل پیام‌های یک thread ذخیره می‌شود. کاهش زمینه لزوماً تاریخچهٔ قبلی checkpoint را حذف نمی‌کند. شناسهٔ thread را سرویس تعیین می‌کند؛ خود شناسه جای مجوز دسترسی نیست.

## آزمایش
```python
from langgraph.graph import START,END,MessagesState,StateGraph
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage
g=StateGraph(MessagesState)
g.add_node("receive", lambda state:{})
g.add_edge(START,"receive").add_edge("receive",END)
app=g.compile(checkpointer=InMemorySaver())

a={"configurable":{"thread_id":"customer-a"}}
b={"configurable":{"thread_id":"customer-b"}}
app.invoke({"messages":[HumanMessage(content="پرونده ۱۷")]},a)
app.invoke({"messages":[HumanMessage(content="پرونده ۲۲")]},b)
app.invoke({"messages":[HumanMessage(content="هنوز باز است؟")]},a)
def read(config): return [m.content for m in app.get_state(config).values["messages"]]

assert read(a)==["پرونده ۱۷","هنوز باز است؟"]
assert read(b)==["پرونده ۲۲"]
print(read(a),read(b))
```

## تحلیل و معیار
پس از اجرا، app.get_state برای هر thread فقط پیام‌های متعلق به همان thread را نشان می‌دهد.

## تمرین
یک نوبت سوم به رشتهٔ اول اضافه کن و ثابت کن رشتهٔ دوم دست‌نخورده است.
