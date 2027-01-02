# http-header-size-check

Standalone HTTP header size checker with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrsize.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
