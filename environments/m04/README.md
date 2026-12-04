# M04 separate SDK environment

The root lock stays dependency-free. Direct package candidates are LangChain 1.4.2 and langchain-openai 1.6.6, published September 2026; these are not claimed to be latest. The remaining ranges and transitive resolution are not frozen yet.

From repository root, create a separate virtual environment using Python 3.12 or 3.13, activate it, then:
```bash
python -m pip install -r environments/m04/requirements.in
python -m pip check
python -m unittest discover -s tests -p 'test_m04_langchain.py' -v
```
For Jupyter install ipykernel, nbclient and nbformat in this environment, register a kernel, and run scripts/validate_notebooks.py --module M04 --kernel YOUR_KERNEL. Base CI intentionally skips SDK tests when packages absent. Dedicated SDK CI requires actual imports and executes tests and notebooks, records pip freeze as an artifact; this is evidence of that environment, not yet a portable lock. No credentials in CI; tracing off. Use a disposable key only via the local procedure in docs/standards/live-api-testing.md. Do not copy real credentials into source or share them in chat.
