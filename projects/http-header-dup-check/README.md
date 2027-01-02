# http-header-dup-check

Standalone HTTP duplicate header checker with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrdup.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
