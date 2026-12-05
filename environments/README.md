# Foundation environment (M01–M05)

Use CPython 3.12 or 3.13. On Windows, create a fresh virtual environment with `py -3.12 -m venv .venv` or `py -3.13 -m venv .venv`. On Linux and macOS, use `python3.12 -m venv .venv` or `python3.13 -m venv .venv`. Activate it, or use its interpreter directly at `.venv/Scripts/python.exe` on Windows or `.venv/bin/python` on Linux and macOS.

From the repository root:

```bash
python -m pip install --require-hashes -r environments/foundation.lock.txt
python -m pip check
python -m unittest discover -s tests -v
python scripts/validate_notebooks.py --module M01 --kernel python3
```

Repeat the notebook command for M02 through M05. Run it from the fresh environment so its default `python3` kernel uses the same interpreter. The validator lists excluded network-dependent cells. Live inference follows the [instructor procedure](../docs/standards/live-api-testing.md). JupyterLab may be installed separately as a viewer.

The lock combines the module input lists, the execution kernel tools and the Python media tools. The resolver command appears in the lock header. Regenerate after an intentional input change and verify with fresh 3.12 and 3.13 environments. Media rendering additionally requires LibreOffice, Poppler, Fontconfig and Vazirmatn, as installed by the publication workflow. See the [foundation acceptance report](../docs/production/foundation-acceptance-report.md).
