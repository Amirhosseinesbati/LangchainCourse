# M07 production checkpoint

2026-12-04: owner explicitly requested proceeding into M07. M06 remains unaccepted; previous live, media and Windows gates are unchanged. No merge to main, release, recording or Freeze authorized. All 149 units remain subject to review.

Scope: approved curriculum M07.01–09; Learning LangChain chapter 3 (printed pages 57–93) and chapter 10 self-corrective RAG (217–223). Chapter 3 retrieval, query transformation, rewrite, multi-query, RRF, HyDE, routing and construction were inspected in the provided book; advanced topics are original expansions. Current official LangGraph custom RAG and LangChain SQL tutorial and primary paper abstracts for HyDE, CRAG, Adaptive-RAG, GraphRAG and ColBERTv2 checked; remaining source-level details/API integrations require follow-up. Original educational examples; no claim of reproducing full papers.

All nine lesson source packages and standalone notebooks; source slides, Persian notes, teacher guides, exercises and solutions. Separate project notebook and persistent RAG layer over M06 KnowledgeStore with structured claim/quote schema, evidence budget, scope and abstention. Local lexical retrieval, manual geometry examples, real SQLite and LangGraph workflow; real paid/model and network cells marked skip-execution in offline CI. Model outputs not simulated. Tests defined first at commit 7250c24cae067998739fff66b5382b9671b6fb93. Observe RED and GREEN separately. Course media matrix includes M07; existing publication workflow publishes draft binaries only.

Open gates: actual CI, isolated notebooks, draft media publishing and page-level inspection, live AvalAI embedding/chat/structured output/tool/vision, cross-encoder model download and quality, actual project PostgreSQL+provider end-to-end, deep source audit and instructor review. Project baseline hybrid only; advanced labs independent. CRAG/Adaptive/Graph/Multimodal examples limited teaching implementations, not full replications. Quote validation not entailment, no production security guarantee. Freeze remains NO-GO.


## Gate: a citation is not entailment

The runnable engine displays exact evidence excerpts, not generated paraphrases. The regression case pairs a valid Persian quote saying seven days with an invalid claim saying ten; only the cited excerpt may be displayed. This does not certify relevance, conflict resolution or semantic groundedness. The provider path remains unverified.
