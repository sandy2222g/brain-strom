# HTTP Retry Status Checker

Determine whether an HTTP request should be retried based on its status code and method idempotency.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn retrystat.api:app --reload
```
