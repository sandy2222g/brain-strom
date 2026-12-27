# HTTP Method Reference

Quick reference for standard HTTP request methods and their safety, idempotency, caching, and request-body semantics.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn httpmethods.api:app --reload
```
