# http-header-to-json

Standalone HTTP headers to JSON converter with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdr2json.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
