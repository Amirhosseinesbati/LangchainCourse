# WorkflowOS | پروژهٔ عملی M08

یک سامانهٔ محلی رسیدگی به درخواست. درخواست زیر آستانه به‌صورت خودکار ثبت می‌شود. از آستانهٔ ۱۰۰٫۰۰ به بالا گردش‌کار متوقف می‌شود تا بازبین به‌صراحت تأیید یا رد کند. پیش از تأیید، رکورد نهایی ساخته نمی‌شود.

```bash
python -m pip install --require-hashes -r environments/foundation.lock.txt
python -m projects.workflow_os
python -m unittest discover -s tests -p test_m08_langgraph.py -v
```

[سورس پروژه](../../../projects/workflow_os/workflow.py). نمونه در حافظه است؛ توقف فرایند تاریخچه را از بین می‌برد. شناسهٔ thread مجوز دسترسی نیست؛ برنامهٔ واقعی باید پیش از اجرای گراف scope را احراز کند. برای اثر بیرونی ابتدا ledger پایدار و اتمیک و آزمون recovery تعریف کنید.

## ادامه پس از بستن برنامه

در همان محیط، وابستگی اختیاری `langgraph-checkpoint-sqlite==3.1.3` را نصب کن. این نسخه در Linux/Python 3.12 به‌صورت جدا از قفل foundation آزمایش می‌شود.

```bash
python -m pip install langgraph-checkpoint-sqlite==3.1.3
python -m projects.workflow_os.restart_demo start --data .workflow-lab --request R-200
python -m projects.workflow_os.restart_demo approve --data .workflow-lab --request R-200
python -m projects.workflow_os.restart_demo status --data .workflow-lab --request R-200
```

این سه فرمان سه فرایند جدا هستند. جدول نهایی یک کلید یکتا به ازای درخواست دارد و ثبت تکراری همان کلید را نادیده می‌گیرد. مدل local در برابر فراخوانی هم‌زمان چند reviewer یا انجام اثر بیرونی تضمین exactly-once نمی‌دهد. پوشهٔ داده را به Git اضافه نکن.
