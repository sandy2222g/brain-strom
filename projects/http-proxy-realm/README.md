# http-proxy-realm

Standalone HTTP `Proxy-Authenticate` realm challenge builder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn pxyrealm.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
