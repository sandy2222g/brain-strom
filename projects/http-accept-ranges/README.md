# HTTP Accept-Ranges Checker

Inspect HTTP `Accept-Ranges` response headers (`bytes` vs `none`).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn accranges.api:app --reload
```
