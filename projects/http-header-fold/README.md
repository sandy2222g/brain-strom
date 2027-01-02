# http-header-fold

Standalone HTTP header folder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrfold.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
