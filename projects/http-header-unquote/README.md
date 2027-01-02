# http-header-unquote

Standalone RFC 9110 HTTP header parameter unquoter with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrunquote.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
