# Visual design system — previous v2 renderer

**Owner review: existing appearance rejected (2026-12-04).** See [v3 editorial design candidate](visual-design-v3.md). The design gate is open. Do not use the previous renderer as the approved final appearance.

این سند مشخصات اولیه است، نه اسلاید رندرشده یا هویت بصری تأییدشده.

- 16:9، پس‌زمینه روشن #F8FAFC، متن #17233B، accent #0E7490؛ نسخه تاریک برای کد #0F172A با متن #E2E8F0. رنگ مکمل برای research #6D28D9 و warning #92400E؛ رنگ تنها نشانگر معنایی نباشد.
- فونت فارسی پیشنهادی Vazirmatn (بررسی مجوز/نصب)، انگلیسی sans-serif، monospace برای کد. RTL برای پاراگراف فارسی؛ LTR برای کد و فرمول؛ تست متن مختلط و اعداد. حداقل 28pt بدنه و 24pt کد به‌عنوان راهنما، در صورت ازدحام تقسیم اسلاید.
- الگوها: title، learning outcomes، intuition، architecture، math، code walkthrough، compare، experiment/results، pitfalls، recap/exercises، sources.
- هر اسلاید یک پیام مرکزی، کد کوتاه و خط‌های معنادار؛ توضیح خط‌به‌خط در speaker notes یا جزوه.
- نمودار علمی: محور، واحد، legend و منبع؛ دیاگرام معماری: مسیر داده و مرز اعتماد؛ از رنگ تزئینی برای ادعای علمی استفاده نشود.
- جزوه: عنوان، ID، اهداف، توضیح مفهومی، مثال، جزئیات، اشتباهات، تمرین، منابع. نسخه کد و تاریخ بررسی مشخص.
- نوت‌بوک: هدف، setup، سلول‌های مستقل و توضیح فارسی، خروجی مورد انتظار، تست، جمع‌بندی؛ بدون secrets.
- فایل editable به همراه PDF قابل خواندن؛ بررسی دستی همه صفحات و تطابق اسلاید با کد. قبل از تولید انبوه، یک نمونه هر نوع اسلاید رندر و ارزیابی شود.

## Typography and visual teaching standard — owner refinement 2026-12-04
Use Vazirmatn (SIL OFL 1.1; reference release v33.003) for Persian text in all printable material and PPTX, regular/bold in current renderer. Optional extra weights or Estedad headings require separate font installation and layout review. DejaVu Sans Mono for code; English labels/formulas in DejaVu Sans. No font files committed. Install from https://github.com/rastikerdar/vazirmatn/releases/tag/v33.003 and check PDF embedded fonts; PPTX may require local font installation. Do not silently substitute another font for final release. Notebook Markdown and GitHub display depend on viewer theme; use a controlled stylesheet for course exports, not a claim that every browser renders Vazirmatn.

## Rich teaching visual standards
A lesson should start with a problem, include a worked example, connect mathematical and computational views, demonstrate mistakes and trade-offs, end with a measurable exercise. Use charts from reproducible numerical examples, editable matrices, diagrams, formulas and concise captions as appropriate. Do not fabricate experimental results, decorate without purpose, or pack entire notes into slides. Distinguish toy examples from real model measurements. Formula, bar and matrix types added to the renderer; inspect all rendered slides and PDF font inventory before final approval. Rebuild previous modules to apply the shared typography.

## Actual deliverables (owner correction)
Persian handout PDF, slide PPTX and slide PDF must be tracked in every lesson folder. Build the handout with Vazirmatn and RTL, readable margins and page numbering; preserve code in LTR mono and references. Export sources remain versioned for reproducibility. Automated page renders/font checks do not replace human visual review. The previous binary-free branch was not an acceptable delivery.
