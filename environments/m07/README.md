# M07 environment

Use the existing foundation lock on Python 3.12 or 3.13 for offline lesson cells. For persistent PostgreSQL project use the verified M06 Linux Python 3.12 constraints and M06 environment guide. Model-dependent notebook cells need a private local .env with AVALAI_API_KEY, AVALAI_MODEL (structured outputs + tools supported), AVALAI_VISION_MODEL (image support). No API keys in Git or chat; no retries by default. Manual Run All can incur cost; each live cell must be tested separately. The cross-encoder notebook requires a separate compatible PyTorch/sentence-transformers environment and model download. No model quality or version compatibility claimed until execution.

```bash
python -m pip install --require-hashes -r environments/foundation.lock.txt
python scripts/validate_notebooks.py --module M07
python -m unittest discover -s tests -p 'test_m07_rag.py' -v
```

The persistent CLI uses the M06 environment, not the cross-encoder environment. Live retrieval, generation, structured output, tool calling, vision and external weight download are acceptance gates. Record resolved versions, model capability and actual outputs without secrets.
