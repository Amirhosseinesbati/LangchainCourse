"""Run each M14 lab in a fresh process, with a Jupyter in-process kernel."""
from importlib.metadata import version
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SKIP_TAG = "skip-execution"


def execute_one(path: Path):
    import nbformat
    from ipykernel.inprocess.manager import InProcessKernelManager

    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    if not nb.metadata.get("course", {}).get("standalone"):
        raise ValueError(f"{path.name} must be a standalone lab")
    kernel = InProcessKernelManager()
    kernel.start_kernel()
    try:
        for cell in nb.cells:
            if cell.cell_type != "code":
                continue
            if cell.outputs or cell.execution_count is not None:
                raise ValueError("Committed source must be unexecuted")
            if SKIP_TAG not in cell.metadata.get("tags", []):
                kernel.kernel.shell.run_cell(cell.source).raise_error()
        if kernel.kernel.shell.user_ns.get("offline_checks_passed") is not True:
            raise RuntimeError("The lab did not reach its final offline assertion")
    finally:
        kernel.shutdown_kernel()


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--worker":
        execute_one(Path(sys.argv[2]))
        return
    if len(sys.argv) != 1:
        raise SystemExit("usage: python scripts/validate_m14.py")
    expected = {"mcp":"2.3.0", "a2a-sdk":"1.4.0", "ag-ui-protocol":"1.0.0"}
    if any(version(name) != tag for name,tag in expected.items()):
        raise RuntimeError("Run with the M14 protocol lock, not foundation")
    notebooks = sorted((ROOT/"modules/M14-agent-protocols").glob("M14.*/notebooks/lab.ipynb"))
    if len(notebooks) != 5:
        raise RuntimeError(f"Expected five labs, found {len(notebooks)}")
    env = os.environ.copy()
    for name in ("PYTHONPATH", "AVALAI_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY",
                 "GOOGLE_API_KEY", "LANGSMITH_API_KEY", "LANGCHAIN_API_KEY", "LANGGRAPH_API_KEY"):
        env.pop(name, None)
    env.update(LANGSMITH_TRACING="false", LANGCHAIN_TRACING_V2="false",
               JUPYTER_PLATFORM_DIRS="1", PYDEVD_DISABLE_FILE_VALIDATION="1")
    for notebook in notebooks:
        with TemporaryDirectory(prefix="m14-isolated-") as work:
            isolated = env | {"IPYTHONDIR":str(Path(work)/"ipython")}
            subprocess.run([sys.executable, "-I", str(Path(__file__).resolve()),
                            "--worker", str(notebook)], cwd=work, env=isolated,
                           timeout=40, check=True)
        print(f"PASS {notebook.parent.parent.name}")


if __name__ == "__main__":
    main()
