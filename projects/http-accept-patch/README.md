# HTTP Accept-Patch Header Parser

Parse HTTP `Accept-Patch` response headers into deduplicated media types and detect RFC 7396 (`merge-patch+json`) and RFC 6902 (`json-patch+json`) support.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn accpatch.api:app --reload
```
