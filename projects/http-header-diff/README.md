# http-header-diff

Standalone HTTP header diff tool with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrdiff.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
