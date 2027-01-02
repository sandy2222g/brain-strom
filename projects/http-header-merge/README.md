# http-header-merge

Standalone HTTP header block merger with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrmerge.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
