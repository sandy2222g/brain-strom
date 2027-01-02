# http-header-rename

Standalone HTTP header renamer with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrrename.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
