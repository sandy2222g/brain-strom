# http-basic-realm

Standalone HTTP Basic `WWW-Authenticate` realm challenge builder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn basicrealm.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
