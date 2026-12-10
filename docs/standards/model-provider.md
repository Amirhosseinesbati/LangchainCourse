# Model provider standard — AvalAI (owner decision, 2026-12-04)

تمام فراخوانی‌های واقعی مدل در مسیر اصلی دوره از AvalAI انجام می‌شود. مثال‌های مستقل از provider، شبیه‌سازی آفلاین و مدل محلی همچنان برای آموزش مفهوم و تست مجازند. No silent fallback to another paid provider.

## Environment
Copy .env.example to a local .env in the repository root. Add your own dedicated AvalAI API key locally. Never share keys in chat, commits, slides, notebooks, traces or screenshots. Do not print the settings object, its asdict, client kwargs, headers, raw exception/request body or environment. Existing environment variables take precedence over .env; use python-dotenv with override=False and an explicit path.

Reference scripts default to `AVALAI_LIVE=0` and use `AVALAI_LIVE=1` for explicit opt-in. Teaching notebooks keep paid SDK cells disabled in the default Run All even when credentials are already present. Enable the setting in that notebook after reading its request budget. A shared private `.env` can be specified with `AVALAI_ENV_FILE`. CI runs without credentials, excludes tagged external cells and records them as unexecuted. Label fixtures and real responses, bound requests, tokens, input and batch sizes, and use a 30-second timeout by default. Beginner demos disable automatic retries. A timeout can occur after billing, so confirm usage before retrying.

## Official endpoints and model selection
Default https://api.avalai.ir/v1. Documented alternatives https://api.avalapis.ir/v1 and https://api.avalai.org/v1; explicitly set one endpoint, never automatically send a key to another domain. The settings helper allowlists exactly these URLs. Never append /chat/completions or /responses to base_url.

Chat candidate: gpt-4.1-mini (documented text-workflow example). Embedding candidate: text-embedding-3-small (documented 1536-dimensional model). These are configurable examples, not tested availability or cheapest/latest model claims. Model availability, cost, context, tool calls, structured output, streaming, reasoning, multimodal, and endpoint support must be verified per model/route/account. No universal capability assumptions. Do not mix embeddings from different models/dimensions in a single index.

## API surfaces
- Direct SDK: OpenAI(api_key=..., base_url=...) using AvalAI credentials, not OpenAI credentials. Teach Chat Completions vs Responses; AvalAI recommends Responses for supported new workflows.
- LangChain: ChatOpenAI from langchain-openai with explicit model, api_key, base_url; SDK route and output compatibility require smoke tests. Provider-specific metadata and features may not be retained by generic OpenAI-compatible wrappers.
- Embeddings: OpenAI SDK or OpenAIEmbeddings with explicit AvalAI credentials/base URL; confirm dimensions and tokenization before indexing.
- Tools: use local, permission-controlled function tools; hosted tool support is model/route-dependent. LangGraph and Deep Agents own orchestration, not the inference provider.
- LangSmith tracing is optional and disabled by default; separate key and consent required, no secret/private data in traces.

## Sources reviewed (2026-12-04, excerpts)
- https://docs.avalai.org/en/api-reference/introduction
- https://docs.avalai.org/en/libraries
- https://docs.avalai.org/en/guides/deployment-checklist
- https://docs.avalai.org/en/news/2025-06-15-expanded-api-access-domains
- https://docs.avalai.org/en/guides/ai-workflows
- https://docs.avalai.org/en/api-reference/embeddings
- https://docs.avalai.org/en/guides/tools
- https://docs.avalai.org/en/guides/function-calling
- https://docs.avalai.org/en/models/index
- https://docs.avalai.org/en/rate-limits
No live requests, billing checks or account-specific capabilities verified in this pass.

## Temporary test credentials
Use a dedicated local temporary key and limited credit; never commit the credential or save it in notebook outputs, logs, artifacts or PRs. Rotate a key disclosed in chat. See [live API test procedure](live-api-testing.md). Live integration tests are never run in public CI. A final audit must cover reachable Git history, releases/artifacts, local secret files, traces and credential revocation by the owner. No absolute deletion guarantee for external systems.

## Owner correction — independent instructional notebooks
The shared provider module is for reference projects and tests, not notebook imports. Repeat visible minimal AvalAI configuration in each relevant notebook; use environment variables and an explicitly configured private .env path; note costs before execution. Do not rely on locating repository root. No real credentials in notebook source or committed outputs. See [notebook standard](notebook-standard.md).
