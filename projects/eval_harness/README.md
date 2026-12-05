# Evaluation Harness | آغاز پروژهٔ M16

این نمونهٔ مقدماتی سه مورد ثابت و دو نسخهٔ خروجی را مقایسه می‌کند. اندازهٔ نمونه نمایندهٔ عملکرد مدل نیست. شناسه و هش dataset، split، recall برای موارد دارای شاهد، تطابق دقیق جواب و معتبر بودن ارجاع جداگانه گزارش می‌شوند. داشتن ارجاع صحیح متن اشتباه را قابل قبول نمی‌کند.

```bash
python -m projects.eval_harness.harness --variant baseline
python -m projects.eval_harness.harness --variant candidate
python -m unittest discover -s tests -p test_m16_eval_seed.py -v
```

این نسخه نه judge پولی، نه LangSmith آنلاین و نه برچسب مستقل انسانی دارد. کنترل اولیهٔ leakage روی گروه و متن نرمال‌شده آزموده شده، اما مشابهت معنایی یا منشأ سند هنوز بررسی نشده است. benchmark چندمرحله‌ای، کالیبراسیون و فاصلهٔ اطمینان در مرحلهٔ M16 اضافه می‌شوند.
