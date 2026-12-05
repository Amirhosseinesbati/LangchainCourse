"""Execute real locally runnable M06 cells in separate Jupyter kernels.
External paid model and weight downloads remain excluded; no fallback.
"""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import nbformat
from nbclient import NotebookClient

root=Path(__file__).resolve().parents[1]
for name in ("AVALAI_API_KEY","OPENAI_API_KEY","LANGSMITH_API_KEY","LANGCHAIN_API_KEY"):
    os.environ.pop(name,None)
os.environ["LANGSMITH_TRACING"]="false"
os.environ["LANGCHAIN_TRACING_V2"]="false"
units=sorted((root/"modules/M06-indexing").glob("M06.*/notebooks/lab.ipynb"))
assert len(units)==8
for path in units:
    nb=nbformat.read(path,as_version=4)
    for cell in nb.cells:
        tags=cell.metadata.get("tags",[])
        if "requires-extra-dependencies" in tags or "requires-postgres" in tags:
            cell.metadata["tags"]=[t for t in tags if t!="skip-execution"]
    with TemporaryDirectory() as d:
        NotebookClient(nb,timeout=240,kernel_name="python3",skip_cells_with_tag="skip-execution",resources={"metadata":{"path":d}}).execute()
    print("PASS integration kernel",path.parent.parent.name,flush=True)
