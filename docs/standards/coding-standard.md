# Coding standard

Python only for programming examples. Baseline 3.12/3.13, pending package compatibility; prefer type hints, explicit dependencies, meaningful names and small modules. Test deterministic logic with unittest or pytest; isolate real API integration tests and secrets. Never commit API keys, private data or commercial books. Use uv lock only once actually generated; do not fabricate versions. Ruff and pytest planned once dependencies are resolved. Validate tool schemas and permissions. Include Windows/Linux instructions where needed.

## Provider configuration
Use shared/avalai.py and the root .env.example for live inference. Explicit live opt-in; no secrets or unbounded paid requests. See [model provider standard](model-provider.md) and [notebook standard](notebook-standard.md). This is a configuration baseline; SDK dependencies and live integration are not yet validated.

## Pedagogy overrides DRY in lab notebooks
The shared helpers described above apply to reusable reference code and projects only. Teaching notebooks implement their own relevant functions, data, adapters and test cases in visible cells. Repeat small setup and AvalAI configuration deliberately. Use no repository-root discovery or shared imports in notebooks. See notebook-standard.md (v2).
