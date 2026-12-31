# HTTP Trailer Header Validator

Validate HTTP `Trailer` field names against RFC 9110 forbidden trailer fields.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn trailhdr.api:app --reload
```
