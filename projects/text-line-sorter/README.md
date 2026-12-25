# Text Line Sorter

Sort text lines alphabetically, by length, or numerically with deduplication and blank-line filtering.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn linesort.api:app --reload
```
