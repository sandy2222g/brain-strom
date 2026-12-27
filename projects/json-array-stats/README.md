# JSON Array Stats

Compute `count`, `sum`, `mean`, `median`, `min`, `max`, `range`, and sample `stdev` for numeric JSON arrays.

## Run

```bash
PYTHONPATH=src uvicorn jarrstats.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
