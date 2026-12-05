# راهنمای مرور و اجرای دوره برای مدرس

این نسخه **پیش‌نویس اجرایی ۱۴۹ درس** در ۲۱ ماژول است؛ تأیید ضبط، انتشار یا آمادگی تولید نیست. هر درس جزوهٔ فارسی، PDF اسلاید و پاورپوینت قابل ویرایش، نوت‌بوک، تمرین، پاسخ، منابع و راهنمای مدرس دارد. این صفحه نقطهٔ شروع خواندن و اجرای دوره به همان ترتیب است.

[سرفصل](../curriculum.md) · [فهرست نسخه‌دار ۱۴۹ درس](course-handoff-index.json) · [معیار اتمام](../standards/course-definition-of-done.md) · [طراحی Modern Editorial v4](../standards/visual-design-v4.md)

## شروع از یک محیط تازه

برای بیشتر درس‌ها از Python 3.12 و [قفل foundation](../../environments/README.md) شروع کن. محیط‌های M13، M14 و M15 را جدا بساز. برای M19 افزونهٔ سرویس را در یک محیط تازه روی قفل پایه اضافه کن. برای مسیرهای یکپارچهٔ اختیاری M06 و M07 ابتدا راهنمای همان ماژول را ببین. Jupyter را با kernel همان محیط باز کن، نه با محیط پیش‌فرض دستگاه.

```bash
python -m pip install --require-hashes -r environments/foundation.lock.txt
python -m unittest discover -s tests -v
python scripts/validate_notebooks.py --module M01 --kernel python3
python scripts/check_course_handoff.py --ref HEAD
```

برای اجرای بدون هزینه، key لازم نیست؛ سلول‌های شبکه یا مدل زنده که skip دارند، نتیجهٔ اجراشده حساب نمی‌شوند. مسیر اجرا در هر ماژول پایین آمده است. اگر خطای runtime یا متن داری، شناسهٔ درس، محیط، خروجی مورد انتظار و مشاهده‌شده را در یک نظر روی PR ثبت کن.

## ترتیب مرور

### M01 | [6 درس](../../modules/M01-python-engineering/README.md)

[M01.01](../../modules/M01-python-engineering/M01.01-introduction/README.md) · [M01.02](../../modules/M01-python-engineering/M01.02-python-fundamentals/README.md) · [M01.03](../../modules/M01-python-engineering/M01.03-advanced-python-design/README.md) · [M01.04](../../modules/M01-python-engineering/M01.04-typing-validation/README.md) · [M01.05](../../modules/M01-python-engineering/M01.05-async-api-engineering/README.md) · [M01.06](../../modules/M01-python-engineering/M01.06-development-workflow/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M01-production-status.md) · [شواهد رسانه](media-manifest.json)

`python scripts/validate_notebooks.py --module M01 --kernel python3`

### M02 | [8 درس](../../modules/M02-llm-foundations/README.md)

[M02.01](../../modules/M02-llm-foundations/M02.01-ai-foundations/README.md) · [M02.02](../../modules/M02-llm-foundations/M02.02-math-foundations/README.md) · [M02.03](../../modules/M02-llm-foundations/M02.03-tokenization/README.md) · [M02.04](../../modules/M02-llm-foundations/M02.04-language-modeling/README.md) · [M02.05](../../modules/M02-llm-foundations/M02.05-transformer-attention/README.md) · [M02.06](../../modules/M02-llm-foundations/M02.06-training-alignment/README.md) · [M02.07](../../modules/M02-llm-foundations/M02.07-inference-sampling/README.md) · [M02.08](../../modules/M02-llm-foundations/M02.08-reasoning-multimodal/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M02-production-status.md) · [شواهد رسانه](media-manifest.json)

`python scripts/validate_notebooks.py --module M02 --kernel python3`

### M03 | [7 درس](../../modules/M03-prompt-engineering/README.md)

[M03.01](../../modules/M03-prompt-engineering/M03.01-direct-api/README.md) · [M03.02](../../modules/M03-prompt-engineering/M03.02-messages-trust/README.md) · [M03.03](../../modules/M03-prompt-engineering/M03.03-few-shot/README.md) · [M03.04](../../modules/M03-prompt-engineering/M03.04-decomposition/README.md) · [M03.05](../../modules/M03-prompt-engineering/M03.05-structured-output/README.md) · [M03.06](../../modules/M03-prompt-engineering/M03.06-prompt-evaluation/README.md) · [M03.07](../../modules/M03-prompt-engineering/M03.07-model-selection/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M03-production-status.md) · [شواهد رسانه](media-manifest.json)

`python scripts/validate_notebooks.py --module M03 --kernel python3`

### M04 | [7 درس](../../modules/M04-langchain-core/README.md)

[M04.01](../../modules/M04-langchain-core/M04.01-ecosystem-agent/README.md) · [M04.02](../../modules/M04-langchain-core/M04.02-chat-models/README.md) · [M04.03](../../modules/M04-langchain-core/M04.03-messages-content/README.md) · [M04.04](../../modules/M04-langchain-core/M04.04-prompts-parsers/README.md) · [M04.05](../../modules/M04-langchain-core/M04.05-runnable-interface/README.md) · [M04.06](../../modules/M04-langchain-core/M04.06-lcel-composition/README.md) · [M04.07](../../modules/M04-langchain-core/M04.07-execution-resilience/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M04-production-status.md) · [شواهد رسانه](media-manifest.json)

`python scripts/validate_notebooks.py --module M04 --kernel python3`

### M05 | [6 درس](../../modules/M05-tools-integrations/README.md)

[M05.01](../../modules/M05-tools-integrations/M05.01-calling-execution/README.md) · [M05.02](../../modules/M05-tools-integrations/M05.02-typed-tool/README.md) · [M05.03](../../modules/M05-tools-integrations/M05.03-schema-toolmessage/README.md) · [M05.04](../../modules/M05-tools-integrations/M05.04-manual-loop/README.md) · [M05.05](../../modules/M05-tools-integrations/M05.05-integrations/README.md) · [M05.06](../../modules/M05-tools-integrations/M05.06-dynamic-permissions/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M05-production-status.md) · [شواهد رسانه](media-manifest.json)

`python scripts/validate_notebooks.py --module M05 --kernel python3`

### M06 | [8 درس](../../modules/M06-indexing/README.md)

[M06.01](../../modules/M06-indexing/M06.01-ir-knowledge-pipeline/README.md) · [M06.02](../../modules/M06-indexing/M06.02-document-parsing/README.md) · [M06.03](../../modules/M06-indexing/M06.03-chunking-metadata/README.md) · [M06.04](../../modules/M06-indexing/M06.04-embedding-models/README.md) · [M06.05](../../modules/M06-indexing/M06.05-vector-search/README.md) · [M06.06](../../modules/M06-indexing/M06.06-vector-databases/README.md) · [M06.07](../../modules/M06-indexing/M06.07-incremental-indexing/README.md) · [M06.08](../../modules/M06-indexing/M06.08-advanced-indexing/README.md)

[محیط](../../environments/m06/README.md) · [شواهد و حدود پذیرش](M06-production-status.md) · [شواهد رسانه](media-manifest.json)

`python scripts/validate_notebooks.py --module M06 --kernel python3`

### M07 | [9 درس](../../modules/M07-rag-engineering/README.md)

[M07.01](../../modules/M07-rag-engineering/M07.01-two-step-rag/README.md) · [M07.02](../../modules/M07-rag-engineering/M07.02-hybrid-mmr/README.md) · [M07.03](../../modules/M07-rag-engineering/M07.03-query-transformation/README.md) · [M07.04](../../modules/M07-rag-engineering/M07.04-hyde-fusion/README.md) · [M07.05](../../modules/M07-rag-engineering/M07.05-reranking/README.md) · [M07.06](../../modules/M07-rag-engineering/M07.06-routing-sql/README.md) · [M07.07](../../modules/M07-rag-engineering/M07.07-context-citations/README.md) · [M07.08](../../modules/M07-rag-engineering/M07.08-advanced-rag/README.md) · [M07.09](../../modules/M07-rag-engineering/M07.09-evaluation-freshness/README.md)

[محیط](../../environments/m07/README.md) · [شواهد و حدود پذیرش](M07-production-status.md) · [شواهد رسانه](media-manifest.json)

`python scripts/validate_notebooks.py --module M07 --kernel python3`

### M08 | [8 درس](../../modules/M08-langgraph/README.md)

[M08.01](../../modules/M08-langgraph/M08.01-state-machines/README.md) · [M08.02](../../modules/M08-langgraph/M08.02-stategraph/README.md) · [M08.03](../../modules/M08-langgraph/M08.03-reducers/README.md) · [M08.04](../../modules/M08-langgraph/M08.04-routing-parallel/README.md) · [M08.05](../../modules/M08-langgraph/M08.05-functional/README.md) · [M08.06](../../modules/M08-langgraph/M08.06-persistence/README.md) · [M08.07](../../modules/M08-langgraph/M08.07-resume/README.md) · [M08.08](../../modules/M08-langgraph/M08.08-subgraphs/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M08-production-status.md) · [شواهد رسانه](M08-M09-media-evidence.json)

`python scripts/validate_notebooks.py --module M08 --kernel python3`

### M09 | [7 درس](../../modules/M09-memory-context/README.md)

[M09.01](../../modules/M09-memory-context/M09.01-state-context/README.md) · [M09.02](../../modules/M09-memory-context/M09.02-short-term/README.md) · [M09.03](../../modules/M09-memory-context/M09.03-long-term/README.md) · [M09.04](../../modules/M09-memory-context/M09.04-compression/README.md) · [M09.05](../../modules/M09-memory-context/M09.05-consolidation/README.md) · [M09.06](../../modules/M09-memory-context/M09.06-selection/README.md) · [M09.07](../../modules/M09-memory-context/M09.07-privacy-eval/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M09-production-status.md) · [شواهد رسانه](M08-M09-media-evidence.json)

`python scripts/validate_notebooks.py --module M09 --kernel python3`

### M10 | [8 درس](../../modules/M10-agent-patterns/README.md)

[M10.01](../../modules/M10-agent-patterns/M10.01-autonomy/README.md) · [M10.02](../../modules/M10-agent-patterns/M10.02-call-chain-router/README.md) · [M10.03](../../modules/M10-agent-patterns/M10.03-workers/README.md) · [M10.04](../../modules/M10-agent-patterns/M10.04-plan-do/README.md) · [M10.05](../../modules/M10-agent-patterns/M10.05-react-tool-first/README.md) · [M10.06](../../modules/M10-agent-patterns/M10.06-replanning/README.md) · [M10.07](../../modules/M10-agent-patterns/M10.07-reflection/README.md) · [M10.08](../../modules/M10-agent-patterns/M10.08-bounded-search/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M10-production-status.md) · [شواهد رسانه](M10-media-evidence.json)

`python scripts/validate_notebooks.py --module M10 --kernel python3`

### M11 | [8 درس](../../modules/M11-agent-middleware/README.md)

[M11.01](../../modules/M11-agent-middleware/M11.01-harness/README.md) · [M11.02](../../modules/M11-agent-middleware/M11.02-state-context-runtime/README.md) · [M11.03](../../modules/M11-agent-middleware/M11.03-lifecycle-hooks/README.md) · [M11.04](../../modules/M11-agent-middleware/M11.04-model-tool-wrappers/README.md) · [M11.05](../../modules/M11-agent-middleware/M11.05-dynamic-policy/README.md) · [M11.06](../../modules/M11-agent-middleware/M11.06-structured-output/README.md) · [M11.07](../../modules/M11-agent-middleware/M11.07-retries-fallbacks-limits/README.md) · [M11.08](../../modules/M11-agent-middleware/M11.08-hitl-stream-steer/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M11-production-status.md) · [شواهد رسانه](M11-media-evidence.json)

`python scripts/validate_notebooks.py --module M11 --kernel python3`

### M12 | [7 درس](../../modules/M12-multi-agent/README.md)

[M12.01](../../modules/M12-multi-agent/M12.01-why-multi-agent/README.md) · [M12.02](../../modules/M12-multi-agent/M12.02-supervisor-hierarchy/README.md) · [M12.03](../../modules/M12-multi-agent/M12.03-context-isolation/README.md) · [M12.04](../../modules/M12-multi-agent/M12.04-handoff-router-skills/README.md) · [M12.05](../../modules/M12-multi-agent/M12.05-async-coordination/README.md) · [M12.06](../../modules/M12-multi-agent/M12.06-shared-state-failures/README.md) · [M12.07](../../modules/M12-multi-agent/M12.07-multi-agent-evaluation/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M12-production-status.md) · [شواهد رسانه](M12-media-evidence.json)

`python scripts/validate_notebooks.py --module M12 --kernel python3`

### M13 | [8 درس](../../modules/M13-deep-agents/README.md)

[M13.01](../../modules/M13-deep-agents/M13.01-harness/README.md) · [M13.02](../../modules/M13-deep-agents/M13.02-planning-checkpoint/README.md) · [M13.03](../../modules/M13-deep-agents/M13.03-backends-offloading/README.md) · [M13.04](../../modules/M13-deep-agents/M13.04-sandbox-interpreter/README.md) · [M13.05](../../modules/M13-deep-agents/M13.05-skills-memory-profiles/README.md) · [M13.06](../../modules/M13-deep-agents/M13.06-subagents/README.md) · [M13.07](../../modules/M13-deep-agents/M13.07-steering-recovery/README.md) · [M13.08](../../modules/M13-deep-agents/M13.08-deep-research-deployment/README.md)

[محیط](../../environments/m13/README.md) · [شواهد و حدود پذیرش](M13-production-status.md) · [شواهد رسانه](M13-media-evidence.json)

`python scripts/validate_m13.py`

### M14 | [5 درس](../../modules/M14-agent-protocols/README.md)

[M14.01](../../modules/M14-agent-protocols/M14.01-mcp-primitives/README.md) · [M14.02](../../modules/M14-agent-protocols/M14.02-mcp-python/README.md) · [M14.03](../../modules/M14-agent-protocols/M14.03-transport-auth/README.md) · [M14.04](../../modules/M14-agent-protocols/M14.04-a2a-cards-tasks/README.md) · [M14.05](../../modules/M14-agent-protocols/M14.05-ag-ui-acp/README.md)

[محیط](../../environments/m14/README.md) · [شواهد و حدود پذیرش](M14-production-status.md) · [شواهد رسانه](M14-media-evidence.json)

`python scripts/validate_m14.py`

### M15 | [6 درس](../../modules/M15-agentic-product/README.md)

[M15.01](../../modules/M15-agentic-product/M15.01-mvp-metrics/README.md) · [M15.02](../../modules/M15-agentic-product/M15.02-chat-copilot/README.md) · [M15.03](../../modules/M15-agentic-product/M15.03-editing-undo/README.md) · [M15.04](../../modules/M15-agentic-product/M15.04-ambient-jobs/README.md) · [M15.05](../../modules/M15-agentic-product/M15.05-streamlit-streaming/README.md) · [M15.06](../../modules/M15-agentic-product/M15.06-trust-feedback/README.md)

[محیط](../../environments/m15/README.md) · [شواهد و حدود پذیرش](M15-production-status.md) · [شواهد رسانه](M15-media-evidence.json)

`python scripts/validate_m15.py`

### M16 | [8 درس](../../modules/M16-evaluation/README.md)

[M16.01](../../modules/M16-evaluation/M16.01-test-layers/README.md) · [M16.02](../../modules/M16-evaluation/M16.02-dataset-leakage/README.md) · [M16.03](../../modules/M16-evaluation/M16.03-human-evaluators/README.md) · [M16.04](../../modules/M16-evaluation/M16.04-judge-calibration/README.md) · [M16.05](../../modules/M16-evaluation/M16.05-groundedness/README.md) · [M16.06](../../modules/M16-evaluation/M16.06-trajectory-evaluation/README.md) · [M16.07](../../modules/M16-evaluation/M16.07-langsmith-experiments/README.md) · [M16.08](../../modules/M16-evaluation/M16.08-paired-regression/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M16-production-status.md) · [شواهد رسانه](M16-media-evidence.json)

`python scripts/validate_m16.py`

### M17 | [6 درس](../../modules/M17-agentops/README.md)

[M17.01](../../modules/M17-agentops/M17.01-signals-correlation/README.md) · [M17.02](../../modules/M17-agentops/M17.02-langsmith-local/README.md) · [M17.03](../../modules/M17-agentops/M17.03-latency-and-cost/README.md) · [M17.04](../../modules/M17-agentops/M17.04-slo-incident/README.md) · [M17.05](../../modules/M17-agentops/M17.05-feedback-regression/README.md) · [M17.06](../../modules/M17-agentops/M17.06-prompt-promotion/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M17-production-status.md) · [شواهد رسانه](M17-media-evidence.json)

`python scripts/validate_m17.py`

### M18 | [7 درس](../../modules/M18-security/README.md)

[M18.01](../../modules/M18-security/M18.01-trust-boundaries/README.md) · [M18.02](../../modules/M18-security/M18.02-untrusted-data/README.md) · [M18.03](../../modules/M18-security/M18.03-roles-and-scope/README.md) · [M18.04](../../modules/M18-security/M18.04-tool-approval/README.md) · [M18.05](../../modules/M18-security/M18.05-privacy-retention/README.md) · [M18.06](../../modules/M18-security/M18.06-gateway-audit/README.md) · [M18.07](../../modules/M18-security/M18.07-defensive-integrity/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M18-production-status.md) · [شواهد رسانه](M18-media-evidence.json)

`python scripts/validate_m18.py`

### M19 | [8 درس](../../modules/M19-deployment/README.md)

[M19.01](../../modules/M19-deployment/M19.01-fastapi-contract/README.md) · [M19.02](../../modules/M19-deployment/M19.02-docker-boundaries/README.md) · [M19.03](../../modules/M19-deployment/M19.03-state-and-cache/README.md) · [M19.04](../../modules/M19-deployment/M19.04-workers-idempotency/README.md) · [M19.05](../../modules/M19-deployment/M19.05-agent-server-contract/README.md) · [M19.06](../../modules/M19-deployment/M19.06-deployment-rollbacks/README.md) · [M19.07](../../modules/M19-deployment/M19.07-bounded-load/README.md) · [M19.08](../../modules/M19-deployment/M19.08-restore-evidence/README.md)

[محیط](../../environments/m19/README.md) · [شواهد و حدود پذیرش](M19-production-status.md) · [شواهد رسانه](M19-media-evidence.json)

`python scripts/validate_m19.py`

### M20 | [6 درس](../../modules/M20-frontier-research/README.md)

[M20.01](../../modules/M20-frontier-research/M20.01-paper-reproduction/README.md) · [M20.02](../../modules/M20-frontier-research/M20.02-graph-multimodal/README.md) · [M20.03](../../modules/M20-frontier-research/M20.03-compute-verification/README.md) · [M20.04](../../modules/M20-frontier-research/M20.04-memory-adaptation/README.md) · [M20.05](../../modules/M20-frontier-research/M20.05-bounded-horizon/README.md) · [M20.06](../../modules/M20-frontier-research/M20.06-research-evidence/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M20-production-status.md) · [شواهد رسانه](M20-media-evidence.json)

`python scripts/validate_m20.py`

### M21 | [6 درس](../../modules/M21-capstone/README.md)

[M21.01](../../modules/M21-capstone/M21.01-architecture-acceptance/README.md) · [M21.02](../../modules/M21-capstone/M21.02-knowledge-service/README.md) · [M21.03](../../modules/M21-capstone/M21.03-runtime-and-memory/README.md) · [M21.04](../../modules/M21-capstone/M21.04-bounded-workers/README.md) · [M21.05](../../modules/M21-capstone/M21.05-eval-observability/README.md) · [M21.06](../../modules/M21-capstone/M21.06-release-rehearsal/README.md)

[محیط](../../environments/README.md) · [شواهد و حدود پذیرش](M21-production-status.md) · [شواهد رسانه](M21-media-evidence.json)

`python scripts/validate_m21.py`

## خروجی‌های پروژه‌های آخر

- M19: در محیط نسخه‌دار سرویس، `python -m scripts.check_m19_api`. آزمون loopback سرویس نمونه با استقرار واقعی Docker یا Agent Server یکسان نیست.
- M20: `python -m projects.research_reproduction_lab.report`. عدد فقط روی دادهٔ ساختگی کوچک است، نه بازتولید مقاله.
- M21: `python -m projects.agent_os.service` و `python -m unittest discover -s tests -p test_m21_agent_os.py -v`. پاسخ مستند، انصراف و توقف پیش از تأیید اجرا می‌شوند؛ انتشار، ارسال یا استقرار واقعی در کار نیست.

## چه چیزهایی هنوز تأیید می‌خواهند؟

۱. مرور یکپارچهٔ مدرس، پیوستگی درس‌ها، درستی علمی و بازبینی PDF/PPTX و دسترس‌پذیری، پیش از Freeze. وجود فایل و تطابق هش، ارزیابی کیفی نیست.
۲. خروجی‌های خارج از فرایند: نمونه‌های مدل زنده، بودجه و شرایط ارائه‌دهنده، احراز هویت و سرویس‌های شبکه و زیرساختی، فقط در محیط مجاز. وضعیت دقیق هر مورد در گزارش ماژول آمده است.
۳. بررسی PR روی همان commit نهایی: CI عمومی، قدم‌های جداگانهٔ قفل SDK، و محدودیت ماتریس رسانه (M01–M07 در workflow تاریخی) را جدا بخوان. بازبینی تمام ۱۴۹ رسانه را از یک چراغ سبز نتیجه نگیر.
۴. گزارش‌های رسانهٔ هر ماژول شواهد ساخت اولیه‌اند. اگر ناشر خودکار، manifest سراسریِ ۱۴۹ درس بسازد، فایل‌های تازه را با آن manifest بررسی کن؛ دستور بالا نسخهٔ مناسب را انتخاب می‌کند. انتشار محتوای دوره، Freeze و ادغام PR تصمیم مدرس/مالک‌اند.
