# HTTP Redirect Status Checker

Inspect standard HTTP redirect status codes (`301`, `302`, `303`, `307`, `308`) for permanence, method preservation, and cacheability.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn redirchk.api:app --reload
```
