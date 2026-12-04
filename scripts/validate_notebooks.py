"""Validate each v2 notebook in an isolated Jupyter working directory."""
import argparse
import ast
import os
from pathlib import Path
from tempfile import TemporaryDirectory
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
    parser.add_argument("--module", required=True)
    parser.add_argument("--kernel", default="python3")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    paths = sorted((root / "modules").glob(f"{args.module}-*/{args.module}.*/notebooks/*.ipynb"))
    if not paths:
        raise SystemExit("No notebooks found")
    for name in ("PYTHONPATH", "AVALAI_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY", "LANGSMITH_API_KEY", "LANGCHAIN_API_KEY"):
        os.environ.pop(name, None)
    os.environ["AVALAI_LIVE"] = "0"
    os.environ["LANGSMITH_TRACING"] = "false"
    os.environ["LANGCHAIN_TRACING_V2"] = "false"
    for path in paths:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        assert_independent(nb)
        with TemporaryDirectory(prefix="course-independent-") as workdir:
            skipped = [c.id for c in nb.cells if "skip-execution" in c.metadata.get("tags", [])]
            NotebookClient(nb, timeout=180, kernel_name=args.kernel, skip_cells_with_tag="skip-execution", resources={"metadata":{"path":workdir}}).execute()
        if skipped:
            print("NOT RUN (external API):", ", ".join(skipped))
        print(f"PASS isolated kernel: {path.relative_to(root)} ({len(nb.cells)} cells)")
    print(f"Executed {len(paths)} notebooks in separate empty directories")


if __name__ == "__main__":
    main()
