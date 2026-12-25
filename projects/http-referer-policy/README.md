# HTTP Referrer-Policy Reference

Lookup and compare standard HTTP `Referrer-Policy` header values and their privacy behavior.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn refpol.api:app --reload
```
