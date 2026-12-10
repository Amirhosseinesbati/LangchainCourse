# برنامهٔ دوره ۱.۱ — پیش‌نویس بازبینی

۲۱ ماژول و ۱۴۹ واحد آموزشی. شماره‌های زیر ترتیب مرجع‌اند. برای ترتیب مطالعه، از شروع سریع و [مسیر یادگیری](learning-paths.md) وارد شوید. مسئله، تمرین، مرجع و نوت‌بوک هر واحد در [برنامهٔ تفصیلی](detailed-plans/README.md) ثبت شده است.

## M01 — Python & Software Engineering
مرجع کتاب: تکمیلی  
پیش‌نیاز: ندارد  
پروژه: Python API client

- M01.01: معرفی دوره و محیط توسعه
- M01.02: Python مقدماتی و ساختارهای داده
- M01.03: Python پیشرفته، OOP و اصول طراحی
- M01.04: Typing، Pydantic و JSON Schema
- M01.05: Asyncio، Concurrency، HTTP و API
- M01.06: Git، وابستگی‌ها، pytest و Debugging

## M02 — LLM & Generative AI Foundations
مرجع کتاب: مقدمه  
پیش‌نیاز: M01  
پروژه: Attention and sampling lab

- M02.01: تاریخچه AI و مدل‌های بنیادی
- M02.02: جبر خطی، احتمال و بهینه‌سازی
- M02.03: Tokenization و BPE
- M02.04: Language Modeling و Autoregressive Generation
- M02.05: Transformer و Attention
- M02.06: Pretraining، SFT، RLHF و DPO
- M02.07: Inference، Sampling، KV Cache و Quantization
- M02.08: Reasoning، Multimodality و محدودیت‌ها

## M03 — LLM Interaction & Prompt Engineering
مرجع کتاب: مقدمه؛ فصل ۱، ص ۷–۱۵  
پیش‌نیاز: M01، M02  
پروژه: Prompt comparison lab

- M03.01: API مستقیم مدل‌ها
- M03.02: پیام‌ها و نقش‌ها
- M03.03: Zero-shot و Few-shot
- M03.04: Decomposition و Self-consistency
- M03.05: Structured Output و Constrained Generation
- M03.06: Prompt Evaluation و Versioning
- M03.07: انتخاب مدل، هزینه و کیفیت

## M04 — LangChain Core
مرجع کتاب: فصل ۱، ص ۱–۲۲  
پیش‌نیاز: M01، M03  
پروژه: Structura AI

- M04.01: معماری اکوسیستم و اولین ایجنت ساده
- M04.02: Chat Models و init_chat_model
- M04.03: Messages و Content Blocks
- M04.04: Prompts، Parsers و Structured Output
- M04.05: Runnable Interface
- M04.06: LCEL، Composition و Branching
- M04.07: Streaming، Async، Batch، Retry و Fallback

## M05 — Tools & Integrations
مرجع کتاب: فصل ۶، ص ۱۳۵–۱۵۳  
پیش‌نیاز: M04  
پروژه: ToolPilot

- M05.01: Tool Calling در برابر اجرای واقعی
- M05.02: ساخت ابزار Python و @tool
- M05.03: Tool Schema و ToolMessage
- M05.04: حلقه دستی Model–Tool و مدیریت خطا
- M05.05: Web، API، SQL و Files
- M05.06: Dynamic Tools و Permissions

## M06 — Document Ingestion & Indexing
مرجع کتاب: فصل ۲، ص ۲۳–۵۶  
پیش‌نیاز: M02، M04  
پروژه: Bilingual semantic search

- M06.01: Information Retrieval و Knowledge Pipeline
- M06.02: Parsing، OCR، PDF و جداول
- M06.03: Chunking و Metadata
- M06.04: Sparse/Dense Embeddings و Contrastive Learning
- M06.05: Similarity و Vector Search از پایه
- M06.06: Vector Stores، HNSW و IVF
- M06.07: Incremental Indexing و Deduplication
- M06.08: Multi-vector، Parent-child، RAPTOR و ColBERT

## M07 — Advanced RAG Engineering
مرجع کتاب: فصل ۳؛ فصل ۱۰، Self-Corrective RAG  
پیش‌نیاز: M06، M05  
پروژه: Persian Knowledge Engine

- M07.01: 2-Step RAG و پاسخ مستند
- M07.02: BM25، Dense، Hybrid و MMR
- M07.03: Query Rewriting، Multi-query و Decomposition
- M07.04: HyDE، RAG-Fusion و RRF
- M07.05: Reranking و Late Interaction
- M07.06: Routing، Metadata Filtering و Text-to-SQL
- M07.07: Context Compression، Citations و Abstention
- M07.08: Corrective، Adaptive، Agentic، Graph و Multimodal RAG
- M07.09: Evaluation، Benchmarking و Freshness

## M08 — LangGraph Engineering
مرجع کتاب: فصل‌های ۴، ۵ و ۸  
پیش‌نیاز: M04، M05  
پروژه: WorkflowOS

- M08.01: Graph Theory و State Machines
- M08.02: StateGraph، Nodes و Edges
- M08.03: Reducers و Channels
- M08.04: Conditional Edges، Command، Send و Parallel
- M08.05: Pregel، Supersteps و Functional API
- M08.06: Persistence، Threads، Checkpointers و Stores
- M08.07: Streaming، Interrupts، Resume، Time Travel و Fault Tolerance
- M08.08: Subgraphs، State Migration، Studio و Testing

## M09 — Memory & Context Engineering
مرجع کتاب: فصل‌های ۴ و ۱۱  
پیش‌نیاز: M06، M08  
پروژه: MemoryMate

- M09.01: Context، State و Memory
- M09.02: Short-term Memory
- M09.03: Long-term، Semantic، Episodic و Procedural Memory
- M09.04: Trimming، Summarization و Compression
- M09.05: Storage، Retrieval، Update و Consolidation
- M09.06: Context Engineering، Offloading و Token Budget
- M09.07: Evaluation، Privacy، Forgetting و Poisoning

## M10 — Agent Architecture & Design Patterns
مرجع کتاب: فصل‌های ۵–۸  
پیش‌نیاز: M05، M08  
پروژه: AgentBench Lab

- M10.01: Autonomy و Reliability
- M10.02: LLM Call، Chain و Router
- M10.03: Chaining، Parallelization و Orchestrator-Workers
- M10.04: Agent Loop و Plan-Do از پایه
- M10.05: ReAct، Always-call-tool-first و Agentic RAG
- M10.06: Plan-and-Execute، Replanning و Decomposition
- M10.07: Reflection، Reflexion و Evaluator-Optimizer
- M10.08: Search-based Planning و Termination

## M11 — LangChain Agent Runtime & Middleware
مرجع کتاب: تکمیل فصل‌های ۶–۸  
پیش‌نیاز: M09، M10  
پروژه: Commercial agent middleware

- M11.01: create_agent و Harness
- M11.02: AgentState، Context Schema و Runtime
- M11.03: Lifecycle Hooks و Middleware
- M11.04: Model/Tool Wrappers و Custom Middleware
- M11.05: Dynamic Prompts، Model Routing و Dynamic Tools
- M11.06: Structured Output Strategies
- M11.07: Retries، Fallbacks، Limits و Guardrails
- M11.08: HITL، Streaming و Steering

## M12 — Multi-Agent Systems
مرجع کتاب: فصل ۷، ص ۱۵۵–۱۷۰  
پیش‌نیاز: M08، M09، M10، M11  
پروژه: ResearchTeam AI

- M12.01: چرا Multi-Agent؟
- M12.02: Supervisor، Hierarchical و Manager-Worker
- M12.03: Subagents، Delegation و Context Isolation
- M12.04: Handoffs، Router و Skills
- M12.05: Parallel و Async Coordination
- M12.06: Shared State، Communication و Failure Modes
- M12.07: Multi-agent Evaluation و Single-agent Baseline

## M13 — Deep Agents & Harness Engineering
مرجع کتاب: تکمیلی  
پیش‌نیاز: M09، M10، M11، M12  
پروژه: DeepResearch Engine

- M13.01: Deep Agents SDK و create_deep_agent
- M13.02: Planning و Long-horizon Execution
- M13.03: Filesystem، Backends و Context Offloading
- M13.04: Sandboxes، Interpreters و Browser Use
- M13.05: Skills، Memory، Profiles، Retrieval و OpenWiki
- M13.06: Static، Dynamic و Async Subagents
- M13.07: Steering، Rubrics، Middleware و Recovery
- M13.08: Deep Research، Managed و Self-hosted

## M14 — Agent Protocols & Interoperability
مرجع کتاب: تکمیلی  
پیش‌نیاز: M05، M11  
پروژه: Knowledge MCP server

- M14.01: MCP Architecture، Tools، Resources و Prompts
- M14.02: MCP Server و Client در Python
- M14.03: Transport، Sessions، Auth و Security
- M14.04: A2A، Agent Cards و Tasks
- M14.05: ACP، AG-UI و Adapters

## M15 — Agentic Product & UX Engineering
مرجع کتاب: فصل‌های ۸ و ۱۱  
پیش‌نیاز: M10، M11  
پروژه: Agent UI

- M15.01: Problem، MVP و Success Metrics
- M15.02: Chatbots و Copilots
- M15.03: Collaborative Editing، Artifacts و Undo
- M15.04: Ambient Agents، Triggers و Jobs
- M15.05: Python UI، Streaming، Streamlit/Gradio
- M15.06: Trust، Feedback و Product Evaluation

## M16 — LLM & Agent Evaluation
مرجع کتاب: فصل ۱۰، ص ۲۱۵–۲۵۰  
پیش‌نیاز: M04  
پروژه: Evaluation harness

- M16.01: Unit، Integration و E2E
- M16.02: Datasets، Ground Truth، Annotation و Leakage
- M16.03: Code-based و Human Evaluators
- M16.04: LLM Judge، Calibration و Pairwise
- M16.05: RAG Evaluation و Groundedness
- M16.06: Agent Trajectories و Tool Calls
- M16.07: LangSmith Experiments و Online/Offline Evals
- M16.08: Regression، Ablation و Confidence Intervals

## M17 — Observability & AgentOps
مرجع کتاب: فصل ۱۰، ص ۲۴۷–۲۵۰  
پیش‌نیاز: M04، M16  
پروژه: AgentOps Studio

- M17.01: Logs، Metrics، Traces و Spans
- M17.02: LangSmith Tracing، Tags و Debugging
- M17.03: Latency، Throughput، Tokens و Cost
- M17.04: Dashboards، Alerts، SLI/SLO و Incidents
- M17.05: Feedback، Failure Mining و Regression Data
- M17.06: Continuous Improvement و Engine

## M18 — Agent Security & Governance
مرجع کتاب: فصل ۹، ص ۲۱۳–۲۱۴؛ تکمیلی  
پیش‌نیاز: M05  
پروژه: Permissioned agent

- M18.01: Threat Modeling و Trust Boundaries
- M18.02: Prompt Injection، Leakage و Excessive Agency
- M18.03: Auth، RBAC و Least Privilege
- M18.04: Sandboxing، Tool Permissions و Approvals
- M18.05: PII، Isolation، Retention و Secrets
- M18.06: Model/Tool Gateway و Audit Trails
- M18.07: Defensive Red Teaming و Supply Chain

## M19 — Production Deployment & Infrastructure
مرجع کتاب: فصل ۹، ص ۱۹۱–۲۱۴  
پیش‌نیاز: M08، M16، M17، M18  
پروژه: Deploy agent service

- M19.01: FastAPI Backend
- M19.02: Linux، Docker و Networking
- M19.03: PostgreSQL، Redis و Persistent State
- M19.04: Workers، Queues، Retry و Idempotency
- M19.05: Agent Server، Assistants، Threads، Runs و Scheduling
- M19.06: Local، LangSmith و Self-hosted Deployment
- M19.07: Scaling، Caching، Limits و Backpressure
- M19.08: CI/CD، Rollback، Backup و Recovery

## M20 — Frontier Agentic AI Research
مرجع کتاب: تکمیلی  
پیش‌نیاز: M07، M12، M13، M16  
پروژه: Research Reproduction Lab

- M20.01: مطالعه و نقد و بازتولید مقاله
- M20.02: Advanced Retrieval، GraphRAG و Multimodal
- M20.03: Reasoning، Test-time Compute و Verification
- M20.04: Agent Learning و Memory Adaptation
- M20.05: Long-horizon، Multi-agent و Computer-use Research
- M20.06: Benchmarks، Ablation و گزارش پژوهشی

## M21 — Production-grade Agentic Platform
مرجع کتاب: ترکیبی  
پیش‌نیاز: M07، M13، M14، M15، M16، M17، M18، M19  
پروژه: AgentOS (پیشنهادی)

- M21.01: Requirements، Architecture و Acceptance Criteria
- M21.02: Core Service، Knowledge Layer و RAG
- M21.03: Memory، Agent Runtime و Tools
- M21.04: Multi-agent، Deep Agents و Access Control
- M21.05: Evaluation، Observability و Security Tests
- M21.06: Deployment، Load Testing، Docs و Release
