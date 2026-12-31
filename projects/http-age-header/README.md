# HTTP Age Header Freshness Calculator

Compare an HTTP `Age` header value against `Cache-Control: max-age` to check remaining TTL and freshness.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn agehdr.api:app --reload
```
