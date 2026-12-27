# JSON Merge Patch

Apply RFC 7396 JSON Merge Patch documents without mutating the target object.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn jmergepatch.api:app --reload
```
