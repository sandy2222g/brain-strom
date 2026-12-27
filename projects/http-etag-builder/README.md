# HTTP ETag Builder

Generate strong or weak HTTP `ETag` headers using SHA-256, SHA-1, or MD5 digests.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn etagbuild.api:app --reload
```
