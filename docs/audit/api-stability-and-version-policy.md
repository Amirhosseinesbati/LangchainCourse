# API stability and version policy — 2026-12-04

Current official pages retrieved: LangChain v1 migration guide; models, messages, tools, structured output, agent and middleware overviews; LangGraph graph and functional APIs, persistence and interrupts; Deep Agents overview and selected capabilities; LangSmith evaluation/observability/deployment. Page excerpts and navigation, not full API conformance. See unit-source-map.json.

| Topic | Observed evidence | Teaching decision |
|---|---|---|
| create_agent | D01 D17 D07 | Main route; test exact imports with pinned version |
| Legacy chains/retrievers | D07 | Explain algorithms; verify langchain-classic replacements individually |
| Structured output | D08 D19 | Distinguish model-level vs agent-level; validate provider capabilities |
| Retrieval docs | D10 | Previous langchain/retrieval URL redirected to deepagents/retrieval; teach framework-independent retrieval first |
| Persistence | D02 D13 D22 | Test checkpoint isolation, interrupt/resume, idempotency |
| Managed Deep Agents | D03 Beta | Optional; SDK/local path mandatory |
| Profiles, interpreters, event streaming, dynamic subagents | D10 D11 D03 Beta labels observed | Separate optional labs; recheck individual pages |
| Grading rubrics | D11 Beta label observed | Optional; local rubric baseline |
| MCPAdapter | D27 beta, documented langchain[mcp]>=1.4.0 | Separate lab, independent Python protocol example; migration review |
| LLM / Tool Gateway | D28 D29 Beta | Local policy baseline; optional managed labs; access/plan restrictions recheck |

## Version freeze policy
Python 3.12/3.13 remains the existing tested scaffold baseline, not a claim of latest Python. Use version-specific Python docs. PyPI package pages D57–D60 were retrieved but cached; no verified latest release numbers or compatible environment were established. Resolve packages in a clean environment before each production batch; record exact Python, uv, OS and package versions, lockfile, provider/model IDs, API status and evidence. Run uv lock/sync and smoke/unit/integration tests before marking runnable. Do not invent a lockfile or force all experiments into one incompatible environment. Separate core/experimental/research environments when dependency constraints differ. Recheck shortly before global content freeze. Avoid mandatory paid or region-restricted services; provide offline fixtures and local paths, explicitly distinguish simulations from live model tests.

The Anthropic 2024 patterns article D33 now notes tooling has changed; use for conceptual patterns, not as evidence of current SDK APIs. OWASP D34 provides current security guidance entry point; exact controls and publication versions require separate review.
