"""Execute module notebooks in actual Jupyter kernels without storing outputs."""
import argparse
import os
from pathlib import Path
import nbformat
from nbclient import NotebookClient

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--module", required=True)
    parser.add_argument("--kernel", default="python3")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    paths = sorted((root / "modules").glob(f"{args.module}-*/{args.module}.*/notebooks/lab.ipynb"))
    if not paths:
        raise SystemExit("No notebooks found")
    os.environ["AVALAI_LIVE"] = "0"
    os.environ.pop("AVALAI_API_KEY", None)
    for path in paths:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        NotebookClient(nb, timeout=90, kernel_name=args.kernel, resources={"metadata": {"path": str(root)}}).execute()
        print(f"PASS {path.relative_to(root)}")
    print(f"Executed {len(paths)} notebooks")

if __name__ == "__main__":
    main()
