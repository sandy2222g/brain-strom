# CSV Column Selector

Select and reorder specific columns from CSV text using Python's built-in `csv.DictReader` and `csv.DictWriter`.

## Run

```bash
PYTHONPATH=src uvicorn csvselect.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
