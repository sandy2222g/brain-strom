# HTTP Content-Language Parser

Parse HTTP `Content-Language` response headers into deduplicated BCP 47 tags and primary languages.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn clanghdr.api:app --reload
```
