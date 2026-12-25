# HTTP Query Diff

Compare query parameters between two URLs or bare query strings.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn qdiff.api:app --reload
```
