# http-json-to-headers

Standalone JSON to HTTP headers converter with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn json2hdr.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
