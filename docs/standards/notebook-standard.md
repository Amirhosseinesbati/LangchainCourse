# Notebook production standard — independent educational notebooks

**v3 superseding clarification:** [Pedagogy v3](pedagogy-v3.md) takes precedence. Actual model and SDK implementation is the primary teaching path where relevant. Mock examples belong to contract testing or explicitly justified demonstrations, not replacement of required live experiments. Start with the simplest real implementation; add engineering complexity when the lesson requires it. The standalone requirement remains.

**Owner correction (2026-12-04):** the notebook is the primary practical teaching artifact, not a thin consumer of shared implementation. Pedagogical clarity outranks DRY. Repetition of relevant definitions across lessons is intentional. A student must be able to copy a notebook into an empty working directory and execute it in its documented Python/SDK environment without importing anything from this repository or running another notebook first.

## Required structure
- Stable unit ID, objectives, conceptual prerequisites, explicit Python and library dependencies, and what the notebook will build.
- Self-contained small dataset/fixtures; generate local sample files within a temporary directory if needed. No hidden path discovery, sys.path mutation, shared imports, external notebooks, invisible helper code or required downloads unless a documented, optional lab genuinely requires them.
- Teach from first principles where useful: intuition, worked example, incremental implementation, inspection of intermediate outputs, actual library implementation, comparison, deliberate failure cases, exercises and an independently checkable worked solution. Avoid dumping an entire unrelated shared module into a cell.
- Show relevant code and explanations in the notebook; do not make a learner hunt in shared/ or another unit to learn the algorithm. External installed libraries and standard library imports are expected and encouraged. Use Python only.
- Each notebook includes multiple substantive implementation and experiment cells, with Persian explanatory Markdown and clear English code identifiers. Cell count is diagnostic, not a quality target. Longer topics may need multiple complementary notebooks, not one enormous file.
- The student-facing notebook may show a solved walkthrough and a final exercise with a separately labelled solution. Do not equate assertions or fixture outputs with real model performance.
- Keep output cleared in committed .ipynb, with expected results stated or asserted in cells. A separate executed copy may be generated for offline review. No hidden state; Restart & Run All in a clean kernel must pass.

## AvalAI
Live examples use AvalAI only. Repeat the small configuration/SDK code in each relevant notebook so it is visible to the learner. Use environment variables or an explicitly configured local private .env path; never print/store a credential. No dependency on repository-root discovery. RUN_LIVE=False by default; real requests require explicit opt-in by changing RUN_LIVE to True locally, a verified official HTTPS endpoint, bounded request count/token budget, no automatic retries, and no secret in logs. The key previously disclosed in chat was not used. Rotate exposed credentials. CI executes real local computation, SDK construction and targeted contract/failure tests, clears credential variables and disables tracing. Live capabilities are separate evidence and still need validation.

## Acceptance
Static check: no internal repo imports/path hacks; explicit notebook metadata course.standalone=true, an explicit revision, clear learning sections and exercise. Dynamic check: execute actual notebook in an empty temporary working directory with PYTHONPATH removed, live disabled and tracing off. Install declared external packages in a dedicated environment. Optional comparisons must be labelled and tested separately before release. Human checks: depth, sequence, explanation, code readability, outputs, Persian typography and meaningful exercises. Passing CI is not sufficient for recording.

Shared code may remain for independently tested production projects, CI and reference implementations. It must not be a prerequisite for the educational notebook. The full course must be delivered and reviewed before any recording.
