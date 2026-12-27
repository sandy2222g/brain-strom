# Markdown Table Formatter

Convert CSV, TSV, or pipe-separated text into clean, aligned GitHub-Flavored Markdown tables.

## Run

```bash
PYTHONPATH=src uvicorn mdtable.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
