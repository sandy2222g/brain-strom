# Text N-gram Counter

Count word or character n-grams in text and rank the most frequent.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn ngramcnt.api:app --reload
```
