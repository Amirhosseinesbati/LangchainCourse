# Teaching and visual quality gate — v3
Owner feedback, 2026-12-04: existing handouts and slides are not acceptable visually; some exercises are overengineered; real implementations and real experiments must not be replaced by mock-only lessons.

**M06 and subsequent bulk production remain paused. All M01–M05 drafts need another review.** This is a quality decision, not a change to the requirement to finish the entire course before recording.

## Pedagogy: real-first, progressive complexity
1. Begin with a concrete question and the smallest working implementation of the actual concept. Use the actual library, algorithm or service where it is useful for the learning objective.
2. Show what comes in, what happens and what comes out. Let students change one variable and inspect the effect. Each lab remains standalone; repeat necessary code intentionally.
3. Derive or implement from first principles only where doing so illuminates the concept. A Python reimplementation is valuable for attention/BPE/IR math; duplicating an SDK interface solely for architecture is not automatically valuable.
4. Introduce abstraction, classes, validation, dependency injection, tests, retries, persistence, RBAC, observability and deployment when the problem warrants them. Keep advanced hardening in explicitly marked deep-dive or production sections. Retain essential secret hygiene and bounded live requests even in simple demos.
5. The final project may integrate engineering patterns; introductory examples should not be miniature production frameworks.

## Real, reproducible experiments
- Real-first means real SDK calls to AvalAI in model lessons, real embeddings in relevant retrieval lessons, actual vector/graph runtime operations, and actual local files/SQLite/algorithms when the objective requires them.
- Synthetic data is acceptable for privacy and reproducibility. Synthetic data is not a fake implementation. A deterministic local example is real computation, not a substitute for a lesson about model inference.
- Use mocked responses only in explicitly identified contract testing, failure injection, controlled demonstrations, or when the mock itself is the lesson. Never label mock output as live inference, model quality, latency or cost.
- If a provider capability, package, hardware or network is unavailable, still write the real implementation where feasible, document installation and run steps, and record the precise unverified capability as a blocker. Do not silently downgrade the content to a fake substitute. Live execution status: planned / implemented-not-run / attempted-failed / verified (with model, route, versions, date, and sanitized evidence). Offline CI cannot certify live execution.
- AvalAI only for real hosted models. Use a private local .env, a disposable valid key and explicit opt-in. The real path must be the main teaching path, not an afterthought; automatic CI skips paid calls, never changes their outputs to fixture responses. No credentials in Git, notebook outputs, logs or screenshots. Do not reuse the credential exposed in chat; rotate it. Keep requests bounded and no automatic retries in introductory labs.
- Actual live verification remains an acceptance condition for required model-dependent labs before recording. Report failures as failures. No fabricated benchmark values.

## Content coherence
Use the same visible code, terminology, exercise, expected outcome and prerequisites across handout, slides, notebook and instructor plan. Do not reference functions that a student cannot see or has not yet defined. Prefer fewer meaningful examples to redundant ceremony; preserve scientific depth in dedicated explanations.

## Visual review gate
Prior media exports are rejected as design v2, even though they exist and can be decoded. No mass regeneration until an actual editable slide deck and handout preview have been visually reviewed with the owner. Every final PDF page and slide must be inspected for typography, direction, hierarchy, legibility, alignment, code wrapping and meaningful visuals. Automated fonts/page checks are necessary, not sufficient. See visual-design-v3.md. The global course gate and no-recording-before-review policy remain unchanged.
