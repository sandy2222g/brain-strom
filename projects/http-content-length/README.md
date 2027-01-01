# HTTP Content-Length Calculator

Compute exact HTTP `Content-Length` byte counts for any text and encoding.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn clencalc.api:app --reload
```
