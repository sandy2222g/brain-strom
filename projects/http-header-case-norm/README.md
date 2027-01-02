# http-header-case-norm

Standalone HTTP header name case normalizer with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrcase.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
