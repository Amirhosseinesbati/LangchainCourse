# Foundation stabilization checkpoint — 2026-12-04

Baseline head: 899862bf907fb3e8682d8258565892de99d91291. The prior source commit 27736c5bb63d2b42e6267f5ce6dc0a792390aba0 passed Python 3.12/3.13 offline checks, SDK contract checks, notebook/media workflow and publishing. The media manifest confirms 34 units, 134 handout pages and 238 slides (102 binary deliverables). No new visual acceptance inferred from these counts.

## Work in this checkpoint
- DNS lookup failed for the three official AvalAI endpoint hostnames in the execution environment. No credential sent and no paid request attempted. Capability verification remains blocked here; it does not mean the service is down.
- Added instructor-only direct SDK live capability probe for chat, Responses, schema, stream, tools and vision with explicit local authorization. Offline tests: five checker tests passed in local isolated copy. They are NOT live evidence. SDK request compatibility remains unverified against the gateway.
- P01 Structura AI: authored 30 distinct synthetic invoices; demo/dev/test = 6/6/18. Added runnable regex baseline, real LangChain structured extraction implementation, starter, data, tests, rubric and measured local baseline. Five local tests passed. Model comparison still implemented-not-run.
- Replaced outdated toggle instructions in the instructor live-testing guide. Student notebooks remain independent and direct.
- Fresh CI for new changes must be checked separately.

## Remaining gate
Live checks (including async/batch, agent and lesson-specific experiments), comprehensive visual review of actual PDFs and target notebook viewers, full source/pedagogy review, reproducible dependency lock, completion and validation of other foundation projects, instructor materials. No M06 production or recording approval. P01 is a usable initial project, not complete production or final course acceptance.
