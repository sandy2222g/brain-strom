# HTTP Retry-After Parser

Parse HTTP `Retry-After` header values in either integer delay-seconds or HTTP-date format.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn retryafter.api:app --reload
```
