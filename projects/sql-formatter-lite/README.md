# SQL Formatter Lite

Format SQL queries by normalizing whitespace, uppercasing keywords (without altering string literals), and breaking major clauses onto separate lines.

## Run

```bash
PYTHONPATH=src uvicorn sqlfmtlite.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
