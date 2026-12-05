# محیط نسخه‌دار M19

محیط Python 3.12 را جدا از محیط‌های M13 تا M15 بساز. قفل پایه برای Jupyter، PyYAML و LangGraph SDK است. قفل سرویس با محدودیت نسخه‌های قفل پایه تولید شده و FastAPI 0.165.2، uvicorn 0.55.0 و httpx 0.29.0 را نگه می‌دارد.

```bash
python -m venv .venv-m19
source .venv-m19/bin/activate
python -m pip install --require-hashes -r environments/foundation.lock.txt
python -m pip install --require-hashes -r environments/m19/service.lock.txt
python -m ipykernel install --user --name langchain-course-m19 --display-name "Python (course M19)"
python scripts/validate_m19.py
python -m scripts.check_m19_api
```

در PowerShell به‌جای source از `.venv-m19\Scripts\Activate.ps1` استفاده کن. قفل سرویس به‌تنهایی فقط برای اجرای API کافی است، نه برای هر هشت نوت‌بوک. آزمون‌های موجود شبکهٔ واقعی، مدل یا حساب خارجی نمی‌خواهند.
