# محیط پیش‌نویس M13 | Deep Agents

از یک محیط **جدا** و CPython 3.12 استفاده کن. قفل foundation را دست نزن؛ Deep Agents 0.7.44 به LangChain 1.5.2 یا بالاتر نیاز دارد و foundation روی 1.4.2 است.

از ریشهٔ مخزن با Python محیط M13:

```bash
python -m pip install --require-hashes -r environments/m13/agent.lock.txt
python -m pip check
python -I projects/deepresearch_engine/runtime_smoke.py
python scripts/validate_m13.py
```

این smoke test با مدل fixture و backend واقعی StateBackend، نوشتن و بازخواندن فایل **مجازی** را بررسی می‌کند. مجوز اجرای کد، shell، مرورگر یا شبکه ندارد. این محیط فعلاً برای Linux/CPython 3.12 آزموده شده، نه برای Windows، macOS یا نسخهٔ Python دیگر. در اجرای عادیِ درس‌ها، کلید مدل و رهگیری خارجی لازم نیست؛ tracing باید خاموش بماند.

برای بازتولید قفل همان فرمان درج‌شده در ابتدای فایل قفل را با uv اجرا کن. ارتقای وابستگی‌ها بخشی از کار جداگانه با آزمون رگرسیون است. برای وضعیت پذیرش و بخش‌های بیرونی آزمایش‌نشده، [گزارش M13](../../docs/production/M13-production-status.md) را بخوان.
