"""Validate standalone course notebooks in isolated Jupyter working directories."""
import argparse
import ast
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from jupyter_client.kernelspec import KernelSpecManager
import nbformat
from nbclient import NotebookClient


def assert_independent(nb):
    if not nb.metadata.get("course", {}).get("standalone"):
        raise ValueError("Notebook does not declare standalone teaching mode")
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        tree = ast.parse(cell.source)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [name.name for name in node.names]
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    raise ValueError("Relative import in standalone notebook")
                names = [node.module or ""]
            else:
                continue
            if any(name.split(".")[0] in {"shared", "modules", "scripts"} for name in names):
                raise ValueError("Internal repository import")
        if "sys.path" in cell.source:
            raise ValueError("Notebook must not change sys.path")
        if cell.outputs or cell.execution_count is not None:
            raise ValueError("Committed source must have cleared outputs")


def main():
    parser = argparse.ArgumentParser()
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--module")
    selection.add_argument("--all", action="store_true")
    selection.add_argument("--projects", action="store_true", help="Select standalone project notebooks")
    parser.add_argument("--kernel", default="python3")
    parser.add_argument("--evidence", type=Path, help="Write structured offline results")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    module = args.module or "M*"
    pattern = "M*-*/project/notebooks/*.ipynb" if args.projects else f"{module}-*/{module}.*/notebooks/*.ipynb"
    paths = sorted((root / "modules").glob(pattern))
    if not paths:
        raise SystemExit("No notebooks found")
    for name in ("PYTHONPATH", "AVALAI_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY", "LANGSMITH_API_KEY", "LANGCHAIN_API_KEY"):
        os.environ.pop(name, None)
    os.environ["AVALAI_LIVE"] = "0"
    os.environ["LANGSMITH_TRACING"] = "false"
    os.environ["LANGCHAIN_TRACING_V2"] = "false"
    results = []
    for path in paths:
        relative = path.relative_to(root).as_posix()
        row = {"path": relative, "sha256": sha256(path.read_bytes()).hexdigest()}
        results.append(row)
        try:
            nb = nbformat.read(path, as_version=4)
            nbformat.validate(nb)
            assert_independent(nb)
            skipped = [c.id for c in nb.cells if "skip-execution" in c.metadata.get("tags", [])]
            row["excluded_external_cells"] = skipped
            with TemporaryDirectory(prefix="course-independent-") as workdir:
                NotebookClient(
                    nb, timeout=180, kernel_name=args.kernel,
                    skip_cells_with_tag="skip-execution",
                    resources={"metadata": {"path": workdir}},
                ).execute()
            row["status"] = "passed"
            print(f"PASS isolated kernel: {relative} ({len(nb.cells)} cells)", flush=True)
            if skipped:
                print("NOT RUN (external cells):", ", ".join(skipped), flush=True)
        except Exception as error:
            row.update(status="failed", error_type=type(error).__name__)
            print(f"FAIL isolated kernel: {relative}\n{error}", file=sys.stderr, flush=True)
    passed = sum(row["status"] == "passed" for row in results)
    print(f"Passed {passed}/{len(paths)} notebooks in separate empty directories")
    if args.evidence:
        kernel = KernelSpecManager().get_kernel_spec(args.kernel)
        report = {
            "mode": "offline",
            "runner_python": sys.version.split()[0],
            "kernel": args.kernel,
            "kernel_command": Path(kernel.argv[0]).name,
            "passed": passed,
            "total": len(paths),
            "results": results,
        }
        args.evidence.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return int(passed != len(paths))


if __name__ == "__main__":
    raise SystemExit(main())
