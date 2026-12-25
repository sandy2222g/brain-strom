# JSON Escape String

Escape raw text into a JSON-safe string literal with optional surrounding quotes and ASCII escaping.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn jstresc.api:app --reload
```
