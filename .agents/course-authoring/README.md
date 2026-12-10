# مهارت‌های تدوین محتوای دورهٔ LangchainCourse

هر دو مهارت به این مخزن تعلق دارند. بسته را در یک پوشهٔ موقت باز کنید. از داخل پوشه‌ای که `.agents` را دارد، دو پوشهٔ مهارت را در `.agents/skills/` ریشهٔ مخزن و پوشهٔ مشترک را در `.agents/course-authoring/` قرار دهید. اگر مقصد از قبل وجود دارد، فایل‌ها را پیش از ادغام مقایسه کنید. ساختار نصب:

```text
<LangchainCourse>/
  .agents/
    course-authoring/
      README.md
      standards.md
      source-verification.md
      eval-scenarios.md
      test_skill_package.py
    skills/
      langchain-student-notes/SKILL.md
      langchain-instructor-slides/SKILL.md
```

زیرپوشه‌های `references/` و `assets/` هر مهارت را هم کامل کپی کنید. اگر پوشهٔ حاوی ریپو فایل‌های دیگری دارد، ریشهٔ نصب را با `git rev-parse --show-toplevel` مشخص کنید.

Codex را از ریشهٔ مخزن باز کنید. مهارت‌ها را با `/skills` یا انتخاب‌گر مهارت‌ها بررسی کنید. اگر دیده نشدند، نشست جدیدی باز کنید و مسیر و سطح دسترسی پروژه را بررسی کنید.

```text
$langchain-student-notes برای فصل M07 طرح جزوهٔ خودخوان و فهرست شواهد لازم را آماده کن.
$langchain-instructor-slides برای فصل M07 استوری‌بورد یک جلسهٔ ۲۵ دقیقه‌ای را با یادداشت مدرس آماده کن.
```

برای درخواست اجرای کامل، شناسهٔ فصل، مخاطب، فرمت‌ها، نسخهٔ محیط و برای اسلاید مدت جلسه را در صورت امکان بدهید. هر مهارت مسیرها را از استاندارد فعال مخزن می‌خواند. دستور زیر از ریشهٔ بسته یا مخزن فقط با Python 3.12+ اجرا می‌شود:

```text
python -B -m unittest discover -s .agents/course-authoring -p test_skill_package.py -v
```

سناریوهای رفتاری در [راهنمای ارزیابی](eval-scenarios.md) هستند. هنگام نگه‌داری، تغییرهای مشترک را در [استانداردها](standards.md) و [رویهٔ بررسی منابع](source-verification.md) انجام دهید. پس از تغییر محتوا، تست ساختار و سناریوهای مربوط را اجرا کنید. برای قرارداد نصب و فراداده به [راهنمای مهارت‌های Codex](https://developers.openai.com/codex/skills) و [مشخصات Agent Skills](https://agentskills.io/specification) رجوع کنید.
