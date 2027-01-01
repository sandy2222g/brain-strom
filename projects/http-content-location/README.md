# HTTP Content-Location Resolver

Resolve relative or absolute HTTP `Content-Location` headers against a request URL.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn clocparse.api:app --reload
```
