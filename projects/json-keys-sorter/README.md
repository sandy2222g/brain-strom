# JSON Keys Sorter

Recursively sort JSON object keys (ascending or descending) with optional null-value removal.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn jkeysort.api:app --reload
```
