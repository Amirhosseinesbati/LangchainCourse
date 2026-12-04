# M06 lab environment — draft

Use Python 3.12 in a separate virtual environment. From repository root:

```powershell
python -m venv .venv-m06
.\.venv-m06\Scripts\Activate.ps1
python -m pip install -r environments/m06/requirements.in
python -m pip check
python -m pip freeze
```

Record resolved package versions; dependency candidates have not been locked/installed in this checkpoint. The existing foundation CI runs only local cells requiring foundation, and skips tagged integration cells. To run real integrations open each independent notebook and execute the intended cells after setup; no fallback is provided. Live calls incur provider charges. Set AVALAI_API_KEY, AVALAI_MODEL in a private local .env (do not commit). For M06.06 and project, use a test PostgreSQL with pgvector extension enabled. The user's previous host port was 5433, mapped to 5432 in container:

```powershell
docker run --name m06-pg-lab -e POSTGRES_USER=langchain -e POSTGRES_PASSWORD=langchain -e POSTGRES_DB=langchain -p 127.0.0.1:5433:5432 -d pgvector/pgvector:pg16
docker exec m06-pg-lab psql -U langchain -d langchain -c "CREATE EXTENSION IF NOT EXISTS vector"
$env:M06_PG_DSN="postgresql://langchain:langchain@localhost:5433/langchain"
$env:M06_PG_URL="postgresql+psycopg://langchain:langchain@localhost:5433/langchain"
```

If port 5433 is already allocated by the existing test DB, reuse it only after confirming the database and extension; do not start a second container on that port. The sample values are local-only lab values, not production credentials. Avoid exposing the container to the network. The PGVectorStore lab uses a unique table; SQL labs use temporary tables.

OCR: install Tesseract CLI, eng/fas traineddata, and DejaVu Sans font. Verify `tesseract --list-langs`. The English scan is generated in the notebook; test Persian independently.

ColBERT: separate Linux/WSL2 environment with compatible Python/PyTorch and RAGatouille; do not mix it into foundation. Model download and setup need network. This dependency path and actual CPU/GPU performance remain unverified.

Run offline isolated notebook validator after installing foundation: `python scripts/validate_notebooks.py --module M06`. Run M06 source tests: `python -m unittest discover -s tests -p "test_m06*.py" -v`. The project notebook is exercised by test_m06_remaining.py, not the existing lesson-only kernel validator. CI success is not live or media acceptance.
