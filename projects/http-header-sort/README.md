# http-header-sort

Standalone HTTP header sorter with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrsort.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
