# http-header-unfold

Standalone HTTP obs-fold header unfolder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrunfold.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
