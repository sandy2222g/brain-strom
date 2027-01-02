# http-header-trim-values

Standalone HTTP header value whitespace trimmer with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrtrim.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
