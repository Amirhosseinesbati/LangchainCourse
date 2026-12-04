# M04 separate SDK environment

Install the pinned CPython 3.12 or 3.13 [foundation environment](../README.md), which includes the same exact LangChain 1.4.2 and langchain-openai 1.6.6 SDK releases. The root scaffold lock stays dependency-free.

From repository root, create a separate virtual environment using Python 3.12 or 3.13, activate it, then:
```bash
python -m pip install --require-hashes -r environments/foundation.lock.txt
python -m pip check
python -m unittest discover -s tests -p 'test_m04_langchain.py' -v
```
For Jupyter install ipykernel, nbclient and nbformat in this environment, register a kernel, and run scripts/validate_notebooks.py --module M04 --kernel YOUR_KERNEL. Base CI intentionally skips SDK tests when packages absent. Dedicated SDK CI requires actual imports and executes tests and notebooks, records pip freeze as an artifact alongside the dependency lock. No credentials in CI; tracing off. Use a disposable key only via the local procedure in docs/standards/live-api-testing.md. Do not copy real credentials into source or share them in chat.
