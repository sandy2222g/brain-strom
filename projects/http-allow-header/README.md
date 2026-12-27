# HTTP Allow Header Builder

Validate, deduplicate, and canonically sort standard HTTP methods into an `Allow` header.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn allowhdr.api:app --reload
```
