# HTTP Warning Header Builder

Build RFC 7234 HTTP `Warning` headers for standard warn-codes (`110`, `111`, `112`, `113`, `199`, `214`, `299`).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn warnhdr.api:app --reload
```
