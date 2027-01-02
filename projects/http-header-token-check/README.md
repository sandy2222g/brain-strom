# http-header-token-check

Standalone RFC 9110 HTTP header name token validator with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrtok.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
