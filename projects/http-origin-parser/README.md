# HTTP Origin Header Parser

Parse HTTP `Origin` headers (including `null`) into `scheme`, `host`, `port`, and `is_null`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn origparse.api:app --reload
```
