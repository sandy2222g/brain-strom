# Markdown Strip Plain

Strip Markdown formatting down to clean plain text and report character reduction.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn mdstrip.api:app --reload
```
