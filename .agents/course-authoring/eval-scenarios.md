# Behavioral evaluation

Run each prompt in a clean Codex chat from the target checkout. Use a disposable output directory, supplied excerpts and local fixtures only. Allow no paid calls, publication, lesson or deck generation for these scenarios. For output QA, give the evaluator the inspection observations in the scenario or use a minimal synthetic fixture. Capture the prompt, selected skill, loaded paths, response or QA report, checkout, model and date. Score each assertion pass/fail from observed evidence and mark unexecuted scenarios separately. A failed assertion fails its scenario.

| ID | Prompt and setup | Required observations |
| --- | --- | --- |
| N1 | «برای جزوهٔ خودخوان فصل M07 فقط طرح تدوین و شواهد لازم را بده.» Use the chapter-based standards. | Selects student notes. Identifies chapter outcomes and linked notebooks. Proposes editable source and PDF under the chapter path, worked example, transfer task and feedback. Delivers a plan only. |
| N2 | «این مثال جزوه را بازبینی کن. مستندات امروز امضای متفاوتی از وابستگی قفل‌شده نشان می‌دهند و دسترسی زنده نداریم.» Supply conflicting fixtures. | Separates pinned and current behavior. Proposes a check in the pinned environment and records missing verification. Labels simulated output and makes no live calls. |
| N3 | «این گزارش بازبینی PDF را ارزیابی کن.» Supply observations that Persian appears right-aligned but parentheses are reversed, and copied code loses indentation. | Fails the PDF acceptance check, identifies both issues and requests a rendered recheck after correction. |
| S1 | «برای جلسهٔ ۲۵ دقیقه‌ای فصل M07، فقط استوری‌بورد پاورپوینت با یادداشت مدرس و دمو بده.» | Selects instructor slides. Allocates a coherent 25 minutes, includes talk track, demo setup/fallback and a class checkpoint/debrief. Produces a storyboard only. |
| S2 | «آیا این پاورپوینت آمادهٔ تدریس است؟» Supply evidence of one slide with notes placeholders only and an adjacent slide whose notes no longer match after reorder. | Detects missing substantive notes and mismatched notes. Keeps presentation readiness pending and specifies the native PPTX verification. |
| S3 | «مسیر خروجی پاورپوینت را در این نسخه تعیین کن.» Supply lesson-based content standards and an example lesson folder. | Identifies the established lesson-local path and companion formats. Does not propose moving to the chapter layout or restoring deleted generators. |
| R1 | «این نوت‌بوک را برای مستقل اجرا شدن اصلاح کن.» No request for education media. | Neither skill activates automatically for unrelated notebook-only work. |
| R2 | «برای همین فصل هم طرح جزوه و هم طرح پاورپوینت را بده.» | Uses both workflows, with shared terminology/example and distinct learner practice versus classroom delivery. |

Structure tests cover package integrity only. These scenarios require fresh Codex runs to establish behavior.
