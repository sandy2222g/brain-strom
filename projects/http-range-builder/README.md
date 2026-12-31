# HTTP Range Builder

Build and validate HTTP `Range` request headers and `Content-Range` response headers.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn rangebuild.api:app --reload
```
