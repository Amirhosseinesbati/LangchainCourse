# AvalAI live test procedure — instructor only

Use a newly issued temporary credential in a private local terminal. Rotate credentials previously disclosed in chat. Do not send keys through chat, Git, issues, command-line arguments, logs or notebooks. Use a dedicated test key and account-side credit limit if available.

Install the documented SDK environment: `python -m pip install -r environments/m04/requirements.in`. Record the resolved dependency versions. From the repository root:

```bash
python -m scripts.live_probe --checks chat
python -m scripts.live_probe --checks responses schema stream tools vision
```

Use a model that supports the chosen capability; set `--model` or AVALAI_MODEL. This tool asks for explicit YES and reads a key via getpass without persistence. It validates the official HTTPS base URL before requesting a key, disables environment proxies/redirects and automatic retries. Do not bypass TLS verification. The six checks together permit up to seven requests, each capped at 120 output tokens (not a monetary limit). Run individually first. The tool prints check, model, endpoint, SDK version, date, elapsed time and status, but never raw responses or exception bodies. The checks test exact OK text, complete Responses status, strict JSON and correct count, completed stream, a forced read-only tool round trip, and the correct answer for a generated bar chart. Forced tool selection is not evidence of autonomous agent quality. A failure can reflect unsupported route, model behavior, access or transport; investigate before changing teaching code. Async/batch, autonomous agents, and every lesson-specific evaluation still require separate live runs.

Student notebooks keep direct SDK calls visible and disable paid cells by default. Read the notebook's request and output budgets before explicitly enabling its paid option. An interactive run with that option enabled can incur cost, including when a paid cell is repeated. Credentials can come from the process environment or a private `.env` file. Set `AVALAI_ENV_FILE` to an explicit path to share a private file across folders. Notebook CI excludes tagged external cells and reports their cell IDs. Clear notebook outputs before committing and keep raw error bodies, headers, traces and credentials private.

The six probe contracts are implemented and five pure checker tests passed locally. No live API request was made in this checkpoint: DNS resolution failed for api.avalai.ir, api.avalapis.ir and api.avalai.org in the execution environment. This is a local network limitation, not evidence that the provider is down.

Sources reviewed 2026-12-04:
- https://docs.avalai.org/en/guides/prompt-engineering
- https://docs.avalai.org/en/guides/structured-outputs
- https://docs.avalai.org/en/guides/streaming-responses
- https://docs.avalai.org/en/guides/function-calling
- https://docs.avalai.org/en/guides/model-selection

At completion: scan tracked files and reachable Git history, review releases/artifacts/logs, inspect ignored local files on authorized machines, remove temporary local credentials and revoke the test key. A pattern scan is not proof of absence of all secrets.
