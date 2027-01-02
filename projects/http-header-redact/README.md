# http-header-redact

Standalone HTTP sensitive header redactor with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrredact.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
