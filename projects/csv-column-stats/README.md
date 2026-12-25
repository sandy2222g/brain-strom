# CSV Column Stats

Compute numeric or categorical summary statistics for a selected CSV column.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn csvcolstat.api:app --reload
```
