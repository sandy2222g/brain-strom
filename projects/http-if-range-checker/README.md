# HTTP If-Range Checker

Evaluate HTTP `If-Range` conditional request headers against an `ETag` or `Last-Modified` date to decide between `206 Partial Content` and `200 OK`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn ifrange.api:app --reload
```
