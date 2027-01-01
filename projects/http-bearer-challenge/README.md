# http-bearer-challenge

Standalone HTTP Bearer `WWW-Authenticate` challenge builder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn bearerchal.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
