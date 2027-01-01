# HTTP If-Match Checker

Evaluate HTTP `If-Match` conditional request headers against a current `ETag` using RFC 9110 strong comparison.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn ifmatch.api:app --reload
```
