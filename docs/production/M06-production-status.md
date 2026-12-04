# M06 production checkpoint

2026-12-04: owner authorized M06 draft production, not acceptance, recording, merge or release. Foundation acceptance on baseline 81242e5162ac0b9eea086d36ff5a5ffbef2b8fb6 remains NO-GO; preserve prior pending live runs. All 149 units must be completed/reviewed before recording.

M06.01 unchanged: original independent notebook, notes, 14 slides, exercises and tests. Existing evidence RED 47390227582, GREEN 47391034387 (99 passed, one prior media skip on each Python matrix). Real draft media was published on commit 936e81c47c53a5cf8c1699f4021820771bec6222; human review still pending.

M06.02–08: independent notebook, original Persian notes, lesson plan, teacher guide, exercises/solutions, references, editable slide JSON for each. New project notebook for BM25/dense/RRF, metadata/tenant filters and SQL update/delete. M06.01 is not overwritten. New regression gates in tests/test_m06_remaining.py. Current commit adds source only; CI and existing publication workflow results must be separately observed.

Source checks: chapter 2 of attached book; official current LangChain semantic search, recursive splitter, embedding interface and PGVectorStore docs; pgvector README; RAPTOR and ColBERTv2 original paper records. Other library-specific sources listed per lesson are follow-up review targets. PGVector deprecated as of langchain-postgres v0.0.14; use PGVectorStore for new labs. No claim of full replication of RAPTOR; ColBERT model needs download.

Open gates: resolved M06 dependency lock and compatibility on Windows/Linux, real PDF/OCR (including Persian), splitter, AvalAI, FAISS, Qdrant, PostgreSQL and RAGatouille execution; no fabricated external outputs. CI base skips tagged integrations. Existing workflow generates draft binaries; actual completion and visual QA must be checked. Project is an educational notebook, not a production persistent application; needs file-ingestion pipeline, durable schema, concurrency/version guards, independent corpus and full quality evaluation. Instructor review and Freeze remain NO-GO.
