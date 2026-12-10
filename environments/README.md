# Locked notebook environments

Use CPython 3.12 or 3.13. On Windows, create a fresh virtual environment with `py -3.12 -m venv .venv` or `py -3.13 -m venv .venv`. On Linux and macOS, use `python3.12 -m venv .venv` or `python3.13 -m venv .venv`. Activate it, or use its interpreter directly at `.venv/Scripts/python.exe` on Windows or `.venv/bin/python` on Linux and macOS.

From the repository root:

```bash
python -m pip install --require-hashes -r environments/foundation.lock.txt
python -m pip check
python -m unittest discover -s tests -v
python -m ipykernel install --sys-prefix --name course-check
python scripts/validate_notebooks.py --module M01 --kernel course-check --evidence m01-results.json
```

Register the kernel from the activated environment. Use the same command with the module ID and kernel for each module. Foundation covers M01–M12, M16–M18, M20 and M21 for offline notebook execution. Use the separate lock instructions for [M13](m13/README.md), [M14](m14/README.md), [M15](m15/README.md) and [M19](m19/README.md). Register each with its own kernel name. The `--all` option selects every lesson against one kernel and is appropriate only when that kernel has all compatible dependencies. Some modules require different versions of the same dependency.

The validator lists excluded external cells, starts a fresh kernel per notebook and runs it from a separate empty directory. Live inference follows the [instructor procedure](../docs/standards/live-api-testing.md). JupyterLab can be installed separately as a viewer.

Use `--projects --kernel course-check` to validate the two standalone project notebooks in M06 and M07. Optional integration cells use the separate module instructions.

The lock combines the module input lists, the execution kernel tools and the Python media tools. The resolver command appears in the lock header. Regenerate after an intentional input change and verify with fresh 3.12 and 3.13 environments. Media rendering additionally requires LibreOffice, Poppler, Fontconfig and Vazirmatn, as installed by the publication workflow. See the [foundation acceptance report](../docs/production/foundation-acceptance-report.md).
