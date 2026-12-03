---
marp: true
size: 16:9
paginate: true
style: |
  section { font-family: sans-serif; direction: rtl; text-align: right; background: #f7fafc; color: #17233b; padding: 60px; }
  h1, h2 { color: #0e7490; }
  pre, code { direction: ltr; text-align: left; }
---
# LangChain & Agentic AI Engineering
### M01.01 | از مدل تا سیستم
دوره فارسی، Python-only

---
## آیا پاسخ مدل یعنی عمل انجام شده است؟
- مدل: «سفارش لغو شد»
- سیستم: احراز هویت، ابزار، نتیجه واقعی
- عملیات حساس: تأیید و ثبت

---
## یک مدل، یک محصول نیست
- Model: تولید و استدلال
- Harness: دستور، ابزار، context و کنترل
- Runtime: جریان و وضعیت اجرا
- Observability: مشاهده و ارزیابی

---
## نقشه اکوسیستم
- LangChain: ساخت harness قابل تنظیم
- LangGraph: ارکستراسیون stateful
- Deep Agents: planning، filesystem، subagents
- LangSmith: trace و evaluation و deployment

---
## مسیر یادگیری
مبانی → LangChain → RAG → Agents → Production → Research → Capstone

---
## چک محیط
```bash
python --version
git --version
python -m shared.environment
python -m unittest discover -s tests -v
```
بدون کلید API و هزینه در این جلسه.

---
## کلید API را محرمانه نگه دارید
- .env محلی
- .env.example بدون کلید واقعی
- داده آزمایشی غیرخصوصی
- تأیید قبل از عملیات حساس

---
## تمرین و جمع‌بندی
در دستیار سفارش، نقش مدل، ابزار، runtime و کنترل را مشخص کنید.

منابع: Learning LangChain، فصل ۱ ص ۳–۴؛ overview رسمی LangChain، LangGraph، Deep Agents و LangSmith (2026-12-03).
