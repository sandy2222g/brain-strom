# http-header-crlf-check

Standalone HTTP header CRLF/NUL injection checker with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrcrlf.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
