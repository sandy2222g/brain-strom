# Markdown Table to JSON

Parse GitHub-Flavored Markdown (GFM) pipe tables into structured JSON arrays of row objects.

## Run

```bash
PYTHONPATH=src uvicorn mdtbljson.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
