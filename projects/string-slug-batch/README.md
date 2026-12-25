# String Slug Batch

Batch-convert text lines into ASCII URL slugs with unicode folding and duplicate suffixing.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn slugbatch.api:app --reload
```
