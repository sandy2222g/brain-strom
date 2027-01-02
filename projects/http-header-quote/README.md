# http-header-quote

Standalone RFC 9110 HTTP header parameter quoter with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrquote.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
