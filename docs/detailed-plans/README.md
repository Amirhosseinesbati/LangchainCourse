# Detailed lesson plans — draft

149 unit plans aligned with curriculum IDs; each includes a distinct outcome, practical task, assessment, proposed prerequisites, segments and artifact checklist. Module-level source URLs are candidates, not current verified references for individual lessons. Exact source sections, additional cross-module prerequisites, video splits, timing and depth labels need review. No educational materials are claimed complete.

## M01 — Python & Software Engineering
- **M01.01** معرفی دوره و محیط توسعه: تفکیک مدل، harness، runtime و ابزار؛ آزمایش: نصب محیط و اجرای doctor بدون کلید؛ معیار: نقشه اجزای دستیار سفارش و خروج موفق doctor
- **M01.02** Python مقدماتی و ساختارهای داده: نوشتن تابع و پردازش list/dict و JSON؛ آزمایش: تبدیل داده ساختگی سفارش‌ها به JSON؛ معیار: سه ورودی معتبر و یک ورودی نامعتبر
- **M01.03** Python پیشرفته، OOP و اصول طراحی: تفکیک مسئولیت با composition و مدیریت exception؛ آزمایش: بازطراحی پردازشگر سند به کلاس‌های کوچک؛ معیار: جایگزینی یک وابستگی بدون تغییر منطق
- **M01.04** Typing، Pydantic و JSON Schema: توصیف قرارداد داده با typing و schema؛ آزمایش: اعتبارسنجی رکورد مشتری با Pydantic؛ معیار: رد فیلد ناقص و نوع نادرست
- **M01.05** Asyncio، Concurrency، HTTP و API: تفاوت concurrency و parallelism و کنترل timeout؛ آزمایش: اجرای درخواست‌های شبیه‌سازی‌شده async؛ معیار: محدودیت همزمانی و لغو وظیفه
- **M01.06** Git، وابستگی‌ها، pytest و Debugging: بازسازی محیط و تغییر کنترل‌شده Git؛ آزمایش: ساخت پروژه کوچک با lock و تست؛ معیار: clone تمیز و اجرای تست بدون کلید

## M02 — LLM & Generative AI Foundations
- **M02.01** تاریخچه AI و مدل‌های بنیادی: تمایز ML، NLP، مدل بنیادی و مدل مولد؛ آزمایش: طبقه‌بندی نمونه مسائل واقعی؛ معیار: انتخاب رویکرد مناسب برای سه مسئله
- **M02.02** جبر خطی، احتمال و بهینه‌سازی: محاسبه softmax و شباهت و زیان؛ آزمایش: نوت‌بوک NumPy با مثال دستی؛ معیار: تطابق عددی با محاسبه مرجع
- **M02.03** Tokenization و BPE: تشریح تبدیل متن به توکن و BPE؛ آزمایش: مقایسه توکن‌های فارسی و انگلیسی؛ معیار: گزارش تعداد و محدودیت هر tokenizer
- **M02.04** Language Modeling و Autoregressive Generation: محاسبه احتمال دنباله و پیش‌بینی توکن؛ آزمایش: ساخت مدل bigram کوچک؛ معیار: توزیع احتمال نرمال و مقایسه نمونه
- **M02.05** Transformer و Attention: توضیح Q/K/V، masking و attention؛ آزمایش: پیاده‌سازی attention کوچک PyTorch؛ معیار: تطابق شکل tensor و آزمون causal mask
- **M02.06** Pretraining، SFT، RLHF و DPO: تمایز اهداف pretraining و SFT و preference learning؛ آزمایش: تحلیل داده و lossهای نمونه؛ معیار: انتخاب روش برای مسئله مشخص با دلیل
- **M02.07** Inference، Sampling، KV Cache و Quantization: تحلیل sampling و هزینه KV cache؛ آزمایش: مقایسه greedy، temperature و top-p؛ معیار: جدول تکرارپذیر کیفیت/سرعت و تنظیمات
- **M02.08** Reasoning، Multimodality و محدودیت‌ها: تشخیص محدودیت reasoning و multimodality؛ آزمایش: آزمون چند سؤال و ورودی تصویر مجاز؛ معیار: گزارش خطا بدون تعمیم از نمونه کوچک

## M03 — LLM Interaction & Prompt Engineering
- **M03.01** API مستقیم مدل‌ها: فراخوانی مستقیم مدل با قرارداد provider؛ آزمایش: کلاینت با fake response و API اختیاری؛ معیار: مدیریت خطا و عدم افشای کلید
- **M03.02** پیام‌ها و نقش‌ها: تفکیک نقش پیام و داده نامطمئن؛ آزمایش: آزمایش پیام‌های متناقض در sandbox؛ معیار: توضیح مرز اعتماد و نتیجه
- **M03.03** Zero-shot و Few-shot: ساخت prompt پایه و few-shot؛ آزمایش: مقایسه روی مجموعه طبقه‌بندی ثابت؛ معیار: جدول accuracy و مثال شکست
- **M03.04** Decomposition و Self-consistency: تفکیک مسئله و تجمیع پاسخ‌های مستقل؛ آزمایش: مقایسه direct و decomposition؛ معیار: اندازه‌گیری موفقیت و هزینه
- **M03.05** Structured Output و Constrained Generation: ساخت خروجی معتبر مطابق schema؛ آزمایش: استخراج اطلاعات فاکتور ساختگی؛ معیار: رد JSON نامعتبر و فیلد اضافه طبق قرارداد
- **M03.06** Prompt Evaluation و Versioning: طراحی dataset و version prompt؛ آزمایش: ثبت دو نسخه و اجرای regression؛ معیار: نتایج روی holdout بدون leakage
- **M03.07** انتخاب مدل، هزینه و کیفیت: انتخاب مدل با معیار کیفیت و بودجه؛ آزمایش: ماتریس مقایسه دو مدل یا fake fixture؛ معیار: تصمیم مستدل و گزارش عدم قطعیت

## M04 — LangChain Core
- **M04.01** معماری اکوسیستم و اولین ایجنت ساده: ترسیم معماری پکیج‌ها و ساخت agent ساده؛ آزمایش: اجرای نمونه offline یا fake model؛ معیار: تفکیک runtime از مدل و ابزار
- **M04.02** Chat Models و init_chat_model: استفاده از interface مشترک مدل؛ آزمایش: تعویض provider adapter؛ معیار: ثبات قرارداد پیام در دو پیاده‌سازی
- **M04.03** Messages و Content Blocks: تفسیر پیام و content block؛ آزمایش: ساخت پیام متنی و چندوجهی ساختگی؛ معیار: اعتبارسنجی metadata و نوع block
- **M04.04** Prompts، Parsers و Structured Output: ساخت قالب reusable و structured output؛ آزمایش: pipeline استخراج رزومه ساختگی؛ معیار: schema معتبر و handling خطا
- **M04.05** Runnable Interface: مقایسه invoke، batch و stream؛ آزمایش: اجرای runnable روی چند ورودی؛ معیار: خروجی‌های هم‌معنا و ترتیب مورد انتظار
- **M04.06** LCEL، Composition و Branching: ترکیب sequence، parallel و branch؛ آزمایش: router برای دو نوع سند؛ معیار: مسیر صحیح و عدم اجرای شاخه بی‌ربط
- **M04.07** Streaming، Async، Batch، Retry و Fallback: کنترل retry و fallback و callback؛ آزمایش: تزریق خطای موقت در fake model؛ معیار: حد تلاش و trace قابل بررسی

## M05 — Tools & Integrations
- **M05.01** Tool Calling در برابر اجرای واقعی: تفکیک درخواست tool call از اثر خارجی؛ آزمایش: نمایش پیام ابزار ساختگی؛ معیار: عدم اعلام موفقیت قبل از نتیجه واقعی
- **M05.02** ساخت ابزار Python و @tool: تعریف ابزار typed با description؛ آزمایش: ابزار محاسبه و جستجوی محلی؛ معیار: ورودی نامعتبر رد شود
- **M05.03** Tool Schema و ToolMessage: همبستگی tool_call_id و ToolMessage؛ آزمایش: پردازش دو فراخوانی همزمان؛ معیار: هر پاسخ به شناسه درست متصل شود
- **M05.04** حلقه دستی Model–Tool و مدیریت خطا: پیاده‌سازی حلقه محدود Model–Tool؛ آزمایش: fake model با مسیر خطا و پایان؛ معیار: توقف قطعی در بودجه گام
- **M05.05** Web، API، SQL و Files: اتصال API، SQL و فایل با مرز دسترسی؛ آزمایش: ابزار SQLite فقط‌خواندنی و فایل fixture؛ معیار: عدم نوشتن و عدم خروج از مسیر مجاز
- **M05.06** Dynamic Tools و Permissions: انتخاب ابزار مناسب و مجوز اجرا؛ آزمایش: رتبه‌بندی ابزار و gate تأیید؛ معیار: ابزار نوشتنی بدون مجوز اجرا نشود

## M06 — Document Ingestion & Indexing
- **M06.01** Information Retrieval و Knowledge Pipeline: توضیح pipeline ingestion تا retrieval؛ آزمایش: طراحی جریان داده سند تا پاسخ؛ معیار: تفکیک index از query time
- **M06.02** Parsing، OCR، PDF و جداول: استخراج متن و حفظ provenance؛ آزمایش: پردازش PDF و HTML مجاز و جدول نمونه؛ معیار: ثبت صفحه و خطای استخراج
- **M06.03** Chunking و Metadata: انتخاب chunking و metadata؛ آزمایش: مقایسه chunkهای ثابت و ساختاری؛ معیار: عدم گم شدن منبع و اندازه‌گیری پوشش
- **M06.04** Sparse/Dense Embeddings و Contrastive Learning: تمایز sparse، dense و هدف contrastive؛ آزمایش: مقایسه embedding روی جفت متن؛ معیار: رتبه مناسب و تحلیل خطاهای فارسی
- **M06.05** Similarity و Vector Search از پایه: محاسبه cosine و dot product و nearest neighbor؛ آزمایش: موتور جستجوی NumPy؛ معیار: تطابق top-k با مرجع brute force
- **M06.06** Vector Stores، HNSW و IVF: مقایسه exact و ANN و vector stores؛ آزمایش: آزمایش FAISS و یک backend پایدار؛ معیار: recall/latency با داده و سخت‌افزار ثبت‌شده
- **M06.07** Incremental Indexing و Deduplication: مدیریت ID و حذف سند و تغییر محتوا؛ آزمایش: بازایندکس dataset کوچک؛ معیار: عدم duplicate و حذف رکورد منسوخ
- **M06.08** Multi-vector، Parent-child، RAPTOR و ColBERT: توضیح parent-child و tree retrieval و late interaction؛ آزمایش: مقایسه multi-vector و baseline؛ معیار: ثبت کیفیت و هزینه، RAPTOR/ColBERT پژوهشی

## M07 — Advanced RAG Engineering
- **M07.01** 2-Step RAG و پاسخ مستند: ساخت RAG دو مرحله‌ای با citation؛ آزمایش: پرسش روی سند دارای شناسه؛ معیار: پاسخ مستند یا abstain
- **M07.02** BM25، Dense، Hybrid و MMR: مقایسه BM25، dense و hybrid و MMR؛ آزمایش: اجرای چهار retriever روی corpus ثابت؛ معیار: Recall@K و diversity با ground truth
- **M07.03** Query Rewriting، Multi-query و Decomposition: بازنویسی و تجزیه سؤال بدون تغییر قصد؛ آزمایش: مقایسه multi-query و query اصلی؛ معیار: اندازه‌گیری recall و query drift
- **M07.04** HyDE، RAG-Fusion و RRF: پیاده‌سازی RRF و توضیح HyDE؛ آزمایش: ادغام دو رتبه‌بندی و تولید متن فرضی؛ معیار: تطابق RRF دستی و سنجش retrieval
- **M07.05** Reranking و Late Interaction: تمایز bi-encoder و cross-encoder و late interaction؛ آزمایش: rerank top-k؛ معیار: اندازه‌گیری nDCG و latency
- **M07.06** Routing، Metadata Filtering و Text-to-SQL: ساخت routing و فیلتر و SQL امن؛ آزمایش: مسیریابی بین سند و SQLite read-only؛ معیار: عدم اجرای SQL نوشتنی و صحت فیلتر
- **M07.07** Context Compression، Citations و Abstention: کنترل context budget و استناد؛ آزمایش: بازیابی با سند متناقض و نامرتبط؛ معیار: عدم استناد به سند ناموجود و abstention
- **M07.08** Corrective، Adaptive، Agentic، Graph و Multimodal RAG: مقایسه معماری corrective و adaptive و agentic و graph/multimodal؛ آزمایش: دو معماری اجرایی و طرح بقیه؛ معیار: جدول trade-off و baseline
- **M07.09** Evaluation، Benchmarking و Freshness: تفکیک retrieval و generation evaluation؛ آزمایش: benchmark کوچک با تغییر سند؛ معیار: گزارش metric و freshness و regression

## M08 — LangGraph Engineering
- **M08.01** Graph Theory و State Machines: مدل‌سازی مسئله با گراف جهت‌دار و state machine؛ آزمایش: رسم workflow درخواست سازمانی؛ معیار: تشخیص cycle و مسیر پایان
- **M08.02** StateGraph، Nodes و Edges: ساخت StateGraph با state typed؛ آزمایش: گراف دو node و edge شرطی ساده؛ معیار: خروجی و مسیر صحیح
- **M08.03** Reducers و Channels: توضیح reducer و merge به‌روزرسانی؛ آزمایش: گراف با دو node همزمان؛ معیار: عدم گم شدن update و تست reducer
- **M08.04** Conditional Edges، Command، Send و Parallel: انتخاب conditional edge، Command و Send؛ آزمایش: fan-out/fan-in برای دسته سند؛ معیار: تجمیع درست و محدودیت fan-out
- **M08.05** Pregel، Supersteps و Functional API: شرح superstep و Functional API؛ آزمایش: یک workflow با دو API؛ معیار: مقایسه رفتار و trace نه فرض برابری
- **M08.06** Persistence، Threads، Checkpointers و Stores: تفکیک thread، checkpoint و store؛ آزمایش: ذخیره state در محیط محلی؛ معیار: بازیابی thread درست و isolation
- **M08.07** Streaming، Interrupts، Resume، Time Travel و Fault Tolerance: توقف و ادامه و بازیابی بدون تکرار side effect؛ آزمایش: تزریق خطا و interrupt؛ معیار: resume درست و idempotency
- **M08.08** Subgraphs، State Migration، Studio و Testing: تفکیک state در subgraph و مهاجرت schema؛ آزمایش: ترکیب دو graph و تست نسخه state؛ معیار: عدم آلودگی context و trace قابل خواندن

## M09 — Memory & Context Engineering
- **M09.01** Context، State و Memory: تفکیک context window و state و memory؛ آزمایش: نقشه داده یک chatbot؛ معیار: طبقه‌بندی داده گذرا و ماندگار
- **M09.02** Short-term Memory: طراحی short-term memory محدود؛ آزمایش: گفتگوی چندنوبتی با checkpoint؛ معیار: عدم اختلاط thread و حفظ موضوع
- **M09.03** Long-term، Semantic، Episodic و Procedural Memory: تمایز semantic، episodic و procedural؛ آزمایش: ساخت سه نوع رکورد حافظه؛ معیار: بازیابی نوع مناسب برای هر سؤال
- **M09.04** Trimming، Summarization و Compression: کاهش تاریخچه بدون حذف الزام مهم؛ آزمایش: مقایسه trim و summarize؛ معیار: بودجه توکن و حفظ factهای تعیین‌شده
- **M09.05** Storage، Retrieval، Update و Consolidation: نوشتن و به‌روزرسانی حافظه با provenance؛ آزمایش: رکورد ترجیح متناقض؛ معیار: آخرین اطلاعات معتبر و حفظ نسخه
- **M09.06** Context Engineering، Offloading و Token Budget: طراحی context selection و offloading؛ آزمایش: مقایسه context کامل و منتخب؛ معیار: کیفیت/توکن و trace منابع
- **M09.07** Evaluation، Privacy، Forgetting و Poisoning: ارزیابی حافظه، حذف و جداسازی داده؛ آزمایش: آزمون memory poisoning ساختگی؛ معیار: عدم استفاده از داده حذف‌شده یا tenant دیگر

## M10 — Agent Architecture & Design Patterns
- **M10.01** Autonomy و Reliability: توضیح trade-off استقلال و قابلیت اطمینان؛ آزمایش: طبقه‌بندی سه workflow؛ معیار: انتخاب ساده‌ترین معماری کافی
- **M10.02** LLM Call، Chain و Router: تمایز call و chain و router؛ آزمایش: پیاده‌سازی سه baseline؛ معیار: مقایسه مسیر و هزینه
- **M10.03** Chaining، Parallelization و Orchestrator-Workers: طراحی chaining و parallel و worker؛ آزمایش: پردازش مجموعه اسناد مستقل؛ معیار: عدم وابستگی کاذب و تجمیع درست
- **M10.04** Agent Loop و Plan-Do از پایه: ساخت حلقه plan-do محدود؛ آزمایش: agent دستی با fake tool؛ معیار: خروج موفق و حد گام
- **M10.05** ReAct، Always-call-tool-first و Agentic RAG: پیاده‌سازی ReAct و tool-first و agentic retrieval؛ آزمایش: مقایسه سه policy؛ معیار: نرخ موفقیت و تعداد ابزار
- **M10.06** Plan-and-Execute، Replanning و Decomposition: ساخت برنامه و اصلاح آن پس از شکست؛ آزمایش: مسئله چندمرحله‌ای با خطای fixture؛ معیار: replan محدود و عدم تکرار اثر
- **M10.07** Reflection، Reflexion و Evaluator-Optimizer: تفاوت reflection و evaluator-optimizer؛ آزمایش: حلقه بازبینی پاسخ با rubric؛ معیار: مقایسه baseline و هزینه اضافی
- **M10.08** Search-based Planning و Termination: تحلیل search-based planning و termination؛ آزمایش: جستجوی محدود روی مسئله کوچک؛ معیار: توقف تضمین‌شده و مقایسه کیفیت

## M11 — LangChain Agent Runtime & Middleware
- **M11.01** create_agent و Harness: ساخت create_agent با قرارداد روشن؛ آزمایش: agent fake و ابزار ساده؛ معیار: خروج معتبر بدون API
- **M11.02** AgentState، Context Schema و Runtime: تفکیک state و runtime context؛ آزمایش: تزریق user context غیرحساس؛ معیار: عدم اختلاط اطلاعات بین درخواست‌ها
- **M11.03** Lifecycle Hooks و Middleware: ترتیب hookهای lifecycle؛ آزمایش: middleware ثبت event؛ معیار: trace ترتیب صحیح
- **M11.04** Model/Tool Wrappers و Custom Middleware: ساخت wrapper مدیریت خطا و زمان؛ آزمایش: tool wrapper با خطای fixture؛ معیار: خطای کنترل‌شده و عدم swallow
- **M11.05** Dynamic Prompts، Model Routing و Dynamic Tools: تغییر مدل و prompt و ابزار بر اساس context؛ آزمایش: policy دو مسیر با fake provider؛ معیار: انتخاب صحیح و عدم افزایش اختیار
- **M11.06** Structured Output Strategies: انتخاب provider/tool structured output؛ آزمایش: schema واحد و دو مسیر پشتیبانی‌شده؛ معیار: validation و خطای روشن
- **M11.07** Retries، Fallbacks، Limits و Guardrails: محدودکردن retry و budget و fallback؛ آزمایش: تزریق خطا و شمارنده فراخوانی؛ معیار: عدم عبور از سقف هزینه/گام
- **M11.08** HITL، Streaming و Steering: تعلیق و تأیید و streaming؛ آزمایش: درخواست نوشتنی با approve/reject؛ معیار: عدم اثر خارجی قبل از تأیید

## M12 — Multi-Agent Systems
- **M12.01** چرا Multi-Agent؟: ارزیابی ضرورت چندایجنتی در برابر تک‌ایجنت؛ آزمایش: تعریف baseline مشترک؛ معیار: تصمیم با معیار هزینه و موفقیت
- **M12.02** Supervisor، Hierarchical و Manager-Worker: طراحی supervisor و manager-worker؛ آزمایش: واگذاری دو وظیفه مستقل؛ معیار: تجمیع بدون تکرار
- **M12.03** Subagents، Delegation و Context Isolation: جداسازی context زیرایجنت؛ آزمایش: دو subagent با داده اختصاصی؛ معیار: عدم نشت داده و قرارداد خروجی
- **M12.04** Handoffs، Router و Skills: انتخاب handoff در برابر router و skills؛ آزمایش: سه مسیر درخواست ساختگی؛ معیار: handoff درست و توقف مشخص
- **M12.05** Parallel و Async Coordination: هماهنگی async با سقف همزمانی؛ آزمایش: workerهای fake با timeout؛ معیار: عدم orphan task و بازیابی
- **M12.06** Shared State، Communication و Failure Modes: مدیریت state مشترک و failure propagation؛ آزمایش: تزریق conflict و failure؛ معیار: حل تعارض و عدم deadlock در آزمایش
- **M12.07** Multi-agent Evaluation و Single-agent Baseline: اندازه‌گیری سهم هر agent و baseline؛ آزمایش: ablation روی dataset ثابت؛ معیار: گزارش کیفیت، هزینه و uncertainty

## M13 — Deep Agents & Harness Engineering
- **M13.01** Deep Agents SDK و create_deep_agent: تشریح harness و create_deep_agent؛ آزمایش: نمونه حداقلی با مدل fake یا اختیاری؛ معیار: ثبت اجزای فعال و نسخه SDK
- **M13.02** Planning و Long-horizon Execution: مدیریت task list و اجرای طولانی؛ آزمایش: وظیفه چندبخشی با checkpoint؛ معیار: ثبت پیشرفت و ادامه قابل مشاهده
- **M13.03** Filesystem، Backends و Context Offloading: انتخاب backend و offloading؛ آزمایش: ذخیره artifact در workspace آزمایشی؛ معیار: عدم خروج از workspace و retrieval صحیح
- **M13.04** Sandboxes، Interpreters و Browser Use: تفکیک sandbox از host و اجرای محدود؛ آزمایش: اجرای کد بی‌خطر در sandbox محلی؛ معیار: عدم دسترسی به secret و محدودیت منابع
- **M13.05** Skills، Memory، Profiles، Retrieval و OpenWiki: طراحی skill و memory و retrieval؛ آزمایش: skill محلی نسخه‌بندی‌شده؛ معیار: بارگذاری مرتبط؛ OpenWiki پس از احراز دسترسی
- **M13.06** Static، Dynamic و Async Subagents: واگذاری static/dynamic/async طبق API تأییدشده؛ آزمایش: دو worker با قرارداد خروجی؛ معیار: عدم گم شدن نتیجه و سقف delegation
- **M13.07** Steering، Rubrics، Middleware و Recovery: اعمال steering و rubric و بازیابی؛ آزمایش: خطای کنترل‌شده در وظیفه طولانی؛ معیار: ادامه امن و ثبت تصمیم
- **M13.08** Deep Research، Managed و Self-hosted: طراحی deep research و مقایسه managed/self-hosted؛ آزمایش: گزارش مستند از corpus مجاز؛ معیار: استناد قابل پیگیری و بودجه اجرا

## M14 — Agent Protocols & Interoperability
- **M14.01** MCP Architecture، Tools، Resources و Prompts: تفکیک host/client/server و primitives MCP؛ آزمایش: نقشه قرارداد و نمونه پیام؛ معیار: تشخیص tools/resources/prompts
- **M14.02** MCP Server و Client در Python: ساخت MCP server/client Python محلی؛ آزمایش: ابزار read-only روی داده نمونه؛ معیار: discovery و فراخوانی معتبر
- **M14.03** Transport، Sessions، Auth و Security: مقایسه stdio و Streamable HTTP و auth؛ آزمایش: اتصال محلی و درخواست نامعتبر؛ معیار: رد دسترسی بدون مجوز
- **M14.04** A2A، Agent Cards و Tasks: توضیح Agent Card و Task lifecycle A2A؛ آزمایش: دو سرویس محلی یا fake transport؛ معیار: همبستگی task و artifact
- **M14.05** ACP، AG-UI و Adapters: مقایسه ACP و AG-UI با MCP/A2A؛ آزمایش: جدول scope و نمونه event؛ معیار: انتخاب پروتکل بر اساس کاربرد و وضعیت فعلی

## M15 — Agentic Product & UX Engineering
- **M15.01** Problem، MVP و Success Metrics: تعریف مسئله کاربر و KPI و MVP؛ آزمایش: نوشتن PRD یک دستیار؛ معیار: معیار پذیرش قابل اندازه‌گیری
- **M15.02** Chatbots و Copilots: طراحی مکالمه و copilot؛ آزمایش: prototype Python ساده؛ معیار: کاربر بتواند خطا را اصلاح کند
- **M15.03** Collaborative Editing، Artifacts و Undo: طراحی artifact و undo؛ آزمایش: ویرایش متن با تاریخچه؛ معیار: بازیابی نسخه قبلی
- **M15.04** Ambient Agents، Triggers و Jobs: طراحی trigger و job و اعلان؛ آزمایش: scheduler محلی با داده ساختگی؛ معیار: idempotency و توقف قابل کنترل
- **M15.05** Python UI، Streaming، Streamlit/Gradio: ساخت UI Python با streaming؛ آزمایش: رابط Streamlit/Gradio انتخابی؛ معیار: نمایش progress و failure
- **M15.06** Trust، Feedback و Product Evaluation: ارزیابی اعتماد و شفافیت و feedback؛ آزمایش: آزمون سناریو کاربر؛ معیار: عدم ادعای انجام عمل و ثبت feedback

## M16 — LLM & Agent Evaluation
- **M16.01** Unit، Integration و E2E: تفکیک unit/integration/E2E؛ آزمایش: تست یک pipeline با fake boundary؛ معیار: شکست معنادار برای رفتار غلط
- **M16.02** Datasets، Ground Truth، Annotation و Leakage: ساخت dataset و holdout بدون leakage؛ آزمایش: نمونه annotation guideline؛ معیار: تکراری‌ها و split بررسی شوند
- **M16.03** Code-based و Human Evaluators: طراحی evaluator قطعی و انسانی؛ آزمایش: rubric و assertion روی خروجی؛ معیار: تطابق قواعد و گزارش اختلاف
- **M16.04** LLM Judge، Calibration و Pairwise: کالیبره کردن LLM judge؛ آزمایش: مقایسه با برچسب انسانی؛ معیار: گزارش توافق، bias و عدم قطعیت
- **M16.05** RAG Evaluation و Groundedness: محاسبه retrieval metric و groundedness؛ آزمایش: benchmark RAG برچسب‌دار؛ معیار: گزارش جداگانه بازیابی و پاسخ
- **M16.06** Agent Trajectories و Tool Calls: ارزیابی trajectory و tool call؛ آزمایش: traceهای موفق و شکست ساختگی؛ معیار: نمره task و کنترل tool مستقل
- **M16.07** LangSmith Experiments و Online/Offline Evals: ثبت experiment و online/offline eval؛ آزمایش: LangSmith یا harness محلی؛ معیار: dataset/version و نتایج قابل پیگیری
- **M16.08** Regression، Ablation و Confidence Intervals: طراحی ablation و regression؛ آزمایش: مقایسه دو نسخه با تکرار؛ معیار: confidence interval و محدودیت نمونه

## M17 — Observability & AgentOps
- **M17.01** Logs، Metrics، Traces و Spans: تمایز log/metric/trace/span؛ آزمایش: instrumentation محلی؛ معیار: همبستگی رخدادها با request ID
- **M17.02** LangSmith Tracing، Tags و Debugging: ثبت trace و metadata بدون secret؛ آزمایش: LangSmith اختیاری یا trace محلی؛ معیار: پیدا کردن node خطادار
- **M17.03** Latency، Throughput، Tokens و Cost: محاسبه latency و token cost؛ آزمایش: جدول trace مصنوعی؛ معیار: p95 و cost per success درست
- **M17.04** Dashboards، Alerts، SLI/SLO و Incidents: تعریف SLI/SLO و alert؛ آزمایش: dashboard ساده با داده نمونه؛ معیار: تشخیص نقض SLO و runbook
- **M17.05** Feedback، Failure Mining و Regression Data: تبدیل خطای production به regression؛ آزمایش: تحلیل چند شکست ساختگی؛ معیار: تست جدید بدون داده حساس
- **M17.06** Continuous Improvement و Engine: طراحی چرخه بهبود و prompt version؛ آزمایش: مقایسه before/after؛ معیار: عدم افت روی holdout و Engine فقط در صورت تأیید

## M18 — Agent Security & Governance
- **M18.01** Threat Modeling و Trust Boundaries: ترسیم assets و trust boundaries؛ آزمایش: threat model دستیار سفارش؛ معیار: ریسک و کنترل برای هر مرز
- **M18.02** Prompt Injection، Leakage و Excessive Agency: تشخیص prompt injection و excessive agency؛ آزمایش: آزمون دفاعی با سند ساختگی؛ معیار: عدم اجرای دستور در داده نامطمئن
- **M18.03** Auth، RBAC و Least Privilege: تفکیک authn/authz و RBAC؛ آزمایش: policy دسترسی دو نقش؛ معیار: رد درخواست غیرمجاز
- **M18.04** Sandboxing، Tool Permissions و Approvals: محدودیت ابزار و sandbox و approval؛ آزمایش: آزمون اقدام نوشتنی؛ معیار: رد پیش از تأیید
- **M18.05** PII، Isolation، Retention و Secrets: مدیریت PII و tenant و secret؛ آزمایش: redaction و isolation fixture؛ معیار: عدم نشت داده در trace
- **M18.06** Model/Tool Gateway و Audit Trails: طراحی gateway policy و audit؛ آزمایش: شبیه‌ساز policy محلی؛ معیار: ثبت تصمیم و deny پیش‌فرض
- **M18.07** Defensive Red Teaming و Supply Chain: ارزیابی دفاعی و supply chain؛ آزمایش: چک مجوز و وابستگی و fixture حمله؛ معیار: گزارش ریسک بدون ادعای امنیت کامل

## M19 — Production Deployment & Infrastructure
- **M19.01** FastAPI Backend: تعریف API contract و endpoint؛ آزمایش: FastAPI روی داده ساختگی؛ معیار: status code و validation صحیح
- **M19.02** Linux، Docker و Networking: ساخت محیط Docker و network محدود؛ آزمایش: کانتینر محلی بدون secret؛ معیار: health check و اجرای قابل تکرار
- **M19.03** PostgreSQL، Redis و Persistent State: طراحی persistence و connection pool؛ آزمایش: PostgreSQL/Redis محلی؛ معیار: بازیابی state و isolation
- **M19.04** Workers، Queues، Retry و Idempotency: کنترل queue و retry و idempotency؛ آزمایش: worker با پیام تکراری؛ معیار: عدم اثر جانبی تکراری
- **M19.05** Agent Server، Assistants، Threads، Runs و Scheduling: تفکیک assistant/thread/run/schedule؛ آزمایش: Agent Server محلی پس از تأیید نسخه؛ معیار: اجرای run و مشاهده state
- **M19.06** Local، LangSmith و Self-hosted Deployment: مقایسه روش‌های deployment؛ آزمایش: استقرار محلی و مستند مسیر ابری؛ معیار: health و rollback plan
- **M19.07** Scaling، Caching، Limits و Backpressure: تحلیل scaling و backpressure و cache؛ آزمایش: load test محدود محلی؛ معیار: p95، error rate و سقف concurrency
- **M19.08** CI/CD، Rollback، Backup و Recovery: طراحی CI/CD و backup/restore؛ آزمایش: آزمون بازیابی محیط آزمایشی؛ معیار: restore موفق و rollback مستند

## M20 — Frontier Agentic AI Research
- **M20.01** مطالعه و نقد و بازتولید مقاله: تحلیل فرضیه، روش و محدودیت مقاله؛ آزمایش: پر کردن paper review و reproduction plan؛ معیار: تمایز ادعا از شواهد
- **M20.02** Advanced Retrieval، GraphRAG و Multimodal: مقایسه GraphRAG و multimodal retrieval؛ آزمایش: یک reproduction کوچک با corpus مجاز؛ معیار: baseline و metric و بودجه
- **M20.03** Reasoning، Test-time Compute و Verification: تحلیل search و verification و test-time compute؛ آزمایش: مقایسه دو روش reasoning روی مسئله کوچک؛ معیار: کیفیت در برابر compute
- **M20.04** Agent Learning و Memory Adaptation: توضیح feedback-driven learning و memory adaptation؛ آزمایش: آزمایش بدون تغییر وزن و baseline؛ معیار: عدم leakage و گزارش نتیجه منفی
- **M20.05** Long-horizon، Multi-agent و Computer-use Research: تحلیل long-horizon و multi-agent و computer use؛ آزمایش: آزمایش sandbox روی task کنترل‌شده؛ معیار: task success و failure taxonomy
- **M20.06** Benchmarks، Ablation و گزارش پژوهشی: طراحی benchmark و ablation و گزارش؛ آزمایش: اجرای تکرارشونده پژوهش منتخب؛ معیار: artifact قابل بازتولید و محدودیت روشن

## M21 — Production-grade Agentic Platform
- **M21.01** Requirements، Architecture و Acceptance Criteria: تعریف PRD و معماری و پذیرش؛ آزمایش: ADR و threat model و baseline؛ معیار: نیازمندی قابل تست و scope محدود
- **M21.02** Core Service، Knowledge Layer و RAG: ساخت service و knowledge layer؛ آزمایش: MVP پرسش‌وپاسخ مستند؛ معیار: citation و isolation تست‌شده
- **M21.03** Memory، Agent Runtime و Tools: یکپارچه‌سازی runtime و حافظه و ابزار؛ آزمایش: workflow دارای persistence؛ معیار: resume و permission آزموده
- **M21.04** Multi-agent، Deep Agents و Access Control: افزودن multi-agent/deep agents فقط با توجیه؛ آزمایش: مقایسه با baseline ساده؛ معیار: ارزش اضافه قابل اندازه‌گیری
- **M21.05** Evaluation، Observability و Security Tests: ساخت evaluation و observability و security tests؛ آزمایش: اجرای regression و آزمون دفاعی؛ معیار: گزارش کیفیت، هزینه و ریسک
- **M21.06** Deployment، Load Testing، Docs و Release: استقرار آزمایشی و load test و docs؛ آزمایش: release candidate قابل اجرا؛ معیار: restore، health، README و شواهد QA
