# http-header-line-count

Standalone HTTP header line classifier and counter with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrlcnt.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
