# HTTP Vary Header Normalizer

Normalize, deduplicate, and lint HTTP `Vary` response headers.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn varyhdr.api:app --reload
```
