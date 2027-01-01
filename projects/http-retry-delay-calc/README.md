# http-retry-delay-calc

Standalone HTTP exponential backoff retry delay calculator with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn rdelay.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
