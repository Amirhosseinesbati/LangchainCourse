# محیط رابط کاربر | M15

این محیط اختیاری را جدا از foundation، M13 و M14 بساز. قفل برای Python 3.12 تولید شده و نصب روی Linux/CPython 3.12 آزموده شده است.

```bash
python -m pip install --require-hashes -r environments/m15/ui.lock.txt
python -m pip check
python -m projects.agent_ui.check_ui
python -I scripts/validate_m15.py
```

Streamlit 1.68.0 برای اجرای رابط نمونه و AppTest قفل شده است. این آزمون مرورگر یا کلید مدل نمی‌خواهد. اجرای سرور محلی اختیاری است؛ [پروژهٔ Agent UI](../../projects/agent_ui/README.md) مسیر loopback و خاموش‌کردن آمار استفاده را مشخص می‌کند. گیت معیارهای تصویری/مرورگر و کاربر واقعی همچنان باز است. برای شواهد محلی به گزارش M15 مراجعه کن.
