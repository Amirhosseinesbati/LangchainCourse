# قالب پرامپت و خروجی قابل استفاده

ChatPromptTemplate، parser و structured output واقعی را روی مدل سازگار مقایسه کنید.

## مسیر داده در LCEL
ChatPromptTemplate یک dict ورودی را به PromptValue و فهرست پیام تبدیل می‌کند. مدل AIMessage تولید می‌کند. StrOutputParser متن را استخراج می‌کند. اگر خروجی ساختاریافته لازم باشد، از schema و parser استفاده می‌کنیم. در نتیجه نوع داده هر اتصال اهمیت دارد.

## سه ابزار متفاوت
| جزء | نقش |
|---|---|
| ChatPromptTemplate | ساخت پیام از قالب |
| StrOutputParser | استخراج متن |
| PydanticOutputParser | تبدیل متن به مدل ساختاریافته |
| with_structured_output | درخواست ساختار از مدل/adapter سازگار |

parser محلی بعد از تولید متن اجرا می‌شود. constrained output به مدل یا route مربوط است. با include_raw می‌توان parsed و parsing_error را جدا بررسی کرد. این رفتار به نسخه، روش و قابلیت سرویس وابسته است. برای مدل یا مسیر ناسازگار، خطا را ثبت کنید؛ fake model جای آن را نمی‌گیرد.

## مثال حل‌شده
یک تیکت مشکل ورود و غیر فوری داریم؛ category=technical و urgent=False مرجع آموزشی‌اند. ابتدا قالب را مشاهده کنید، سپس مدل را با StrOutputParser فراخوانی کنید. در آزمایش دوم مدل ساختاریافته را اجرا کنید. حتی پاسخ category=billing و urgent=False از نظر schema معتبر است اما معنای غلط دارد.

## مرور
قالب امنیت را تضمین نمی‌کند. parsing موفق نیز معادل صحت یا مجوز نیست. درس M03.05 قرارداد خام API را پوشش داد؛ این درس همان مفهوم را در SDK LangChain اجرا می‌کند. نسخه‌های آینده agent-level structured response در M11 بررسی می‌شوند.

## اجرای آزمایش

محیط SDK M04 را نصب کنید. فایل .env خصوصی و RUN_LIVE=True فقط هنگام اجرای آگاهانه؛ از چاپ کلید یا trace خودداری کنید. مسیر مدل در این درس Chat Completions است. دسترسی مدل/route تأیید نشده.

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
RUN_LIVE = False
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
if RUN_LIVE:
    load_dotenv(".env", override=False)
    model = ChatOpenAI(
        model=os.getenv("AVALAI_MODEL", "gpt-4.1-mini"),
        api_key=os.environ["AVALAI_API_KEY"],
        base_url="https://api.avalai.ir/v1",
        use_responses_api=False,
        max_tokens=120, max_retries=0, timeout=30,
    )
else:
    print("LIVE NOT RUN — no model response generated.")
```

### قالب پیام

قالب reusable با داده جدید پر می‌شود؛ داده را داخل متغیر قرار دهید.

```python
from langchain_core.prompts import ChatPromptTemplate
prompt = ChatPromptTemplate.from_messages([
    ("system", "Classify as billing, technical, or other. Output only the label."),
    ("human", "{ticket}"),
])
value = prompt.invoke({"ticket":"خطای ورود"})
print(value.to_messages())
```

### مدل و StrOutputParser واقعی

نوع ورودی و خروجی هر مرحله را مشاهده کنید؛ مدل در مسیر زنده واقعی است.

```python
if RUN_LIVE:
    try:
        from langchain_core.output_parsers import StrOutputParser
        chain = prompt | model | StrOutputParser()
        label = chain.invoke({"ticket":"خطای ورود"})
        print(label, "correct:", label.strip() == "technical")
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### Schema محلی با Pydantic

ساختار معتبر و معنا را جدا کنید؛ این parser واقعی بدون درخواست خارجی اجرا می‌شود.

```python
from typing import Literal
from pydantic import BaseModel, ConfigDict
from langchain_core.output_parsers import PydanticOutputParser
class Ticket(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    category: Literal["billing","technical","other"]
    urgent: bool
parser = PydanticOutputParser(pydantic_object=Ticket)
print(Ticket.model_json_schema())
assert parser.invoke('{"category":"technical","urgent":false}').urgent is False
```

### خروجی ساختاریافته واقعی

در مدل سازگار، with_structured_output قرارداد schema را به adapter می‌دهد. include_raw شواهد خام و خطای parse را جدا نگه می‌دارد؛ هیچ موفقیت فرضی نداریم.

```python
if RUN_LIVE:
    try:
        structured = model.with_structured_output(
            Ticket, method="json_schema", strict=True, include_raw=True
        )
        structured_prompt = ChatPromptTemplate.from_messages([
            ("system","Classify the ticket and determine urgency."),
            ("human","{ticket}")
        ])
        result = (structured_prompt | structured).invoke({"ticket":"رمز ورود را فراموش کرده‌ام؛ فوری نیست."})
        print("Parsed:", result["parsed"])
        print("Parsing failed:", result["parsing_error"] is not None)
        if result["parsed"] is not None:
            print("Semantic match:", result["parsed"].category=="technical" and result["parsed"].urgent is False)
    except Exception as exc:
        raise RuntimeError(f"Live experiment failed: {type(exc).__name__}") from None
else:
    print("LIVE NOT RUN — no measured result.")
```

### معنا جداست

parser محلی مدل را مجبور به تولید داده درست نمی‌کند؛ پاسخ schema-valid می‌تواند غلط باشد.

```python
wrong = parser.invoke('{"category":"billing","urgent":false}')
assert wrong.category != "technical"
```

## خودآزمایی
تیکت پرداخت را جایگزین کنید و خروجی parsed و parsing_error و صحت معنایی را جدا بررسی کنید.

**معیار پاسخ:** اگر parsed وجود دارد، تنها ساختار تأیید شده است؛ برچسب و فوریت با مرجع مستقل سنجیده می‌شوند.
