# http-header-lookup

Standalone HTTP header lookup tool with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrget.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
