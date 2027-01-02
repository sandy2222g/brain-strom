# http-header-strip-empty

Standalone HTTP empty header stripper with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrstrip.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
