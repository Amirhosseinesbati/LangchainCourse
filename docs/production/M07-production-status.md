# M07 production checkpoint

2026-12-04: owner explicitly requested proceeding into M07. M06 remains unaccepted; previous live, media and Windows gates are unchanged. No merge to main, release, recording or Freeze authorized. All 149 units remain subject to review.

Scope: approved curriculum M07.01–09; Learning LangChain chapter 3 (printed pages 57–93) and chapter 10 self-corrective RAG (217–223). Chapter 3 retrieval, query transformation, rewrite, multi-query, RRF, HyDE, routing and construction were inspected in the provided book; advanced topics are original expansions. Current official LangGraph custom RAG and LangChain SQL tutorial and primary paper abstracts for HyDE, CRAG, Adaptive-RAG, GraphRAG and ColBERTv2 checked; remaining source-level details/API integrations require follow-up. Original educational examples; no claim of reproducing full papers.

All nine lesson source packages and standalone notebooks; source slides, Persian notes, teacher guides, exercises and solutions. Separate project notebook and persistent RAG layer over M06 KnowledgeStore with structured claim/quote schema, evidence budget, scope and abstention. Local lexical retrieval, manual geometry examples, real SQLite and LangGraph workflow; real paid/model and network cells marked skip-execution in offline CI. Model outputs not simulated. Tests defined first at commit 7250c24cae067998739fff66b5382b9671b6fb93. Observe RED and GREEN separately. Course media matrix includes M07; existing publication workflow publishes draft binaries only.

Open gates: actual CI, isolated notebooks, draft media publishing and page-level inspection, live AvalAI embedding/chat/structured output/tool/vision, cross-encoder model download and quality, actual project PostgreSQL+provider end-to-end, deep source audit and instructor review. Project baseline hybrid only; advanced labs independent. CRAG/Adaptive/Graph/Multimodal examples limited teaching implementations, not full replications. Quote validation not entailment, no production security guarantee. Freeze remains NO-GO.


## Gate: a citation is not entailment

The runnable engine displays exact evidence excerpts, not generated paraphrases. The regression case pairs a valid Persian quote saying seven days with an invalid claim saying ten; only the cited excerpt may be displayed. This does not certify relevance, conflict resolution or semantic groundedness. The provider path remains unverified.

## First observed verification and follow-up

- M06 follow-up integration run 47404580173 succeeded (eight kernels, four integration tests including real PGVectorStore CRUD). Live M06 gates and visual review remain open.
- M07 RED 47405390099 failed before module creation; GREEN 47406450036 succeeded on Python 3.12 and 3.13 (112 tests on each, 111 pass and one pre-existing skip). All five M07 tests passed. M07 isolated kernel and editable media job 145298121287 on 47406436022 passed all nine notebooks; paid/network cells skipped as designed. Media generation succeeded in run 47406435989 but publication failed its fast-forward guard when a concurrent extractive-answer commit 67d3a92b advanced the branch. M07 binaries were not present in the tree. Re-trigger publication with updated notes; do not force push.
- Follow-up adds SQLite cleanup, citation provenance result and tests for project notebook, citation offsets and real PostgreSQL RAG boundary. Fixture generator is test-only; no semantic score claimed. New test-first commit 83744c450622c2d327a0f001d685e0477678bf04 and subsequent implementation require their own CI evidence.
- No Freeze: live paid provider, local cross-encoder/weights, independent quality dataset, source and visual QA, and teacher acceptance still pending.

## Editorial follow-up

Added nine worked examples and code excerpts in handouts, three code slides, and a bounded live self-corrective grade/rewrite/generate/answer-grade lab (maximum five model invocations; no web search). The examples remain pedagogical, not paper replications. Re-render and inspect media; verify latest CI and database test separately. Paid model cells remain unexecuted.
