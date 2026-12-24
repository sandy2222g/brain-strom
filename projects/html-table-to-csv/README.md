# HTML Table to CSV

Extract `<table>` elements from HTML and convert each table into normalized CSV output using Python's built-in `HTMLParser` and `csv` modules.

## Run

```bash
PYTHONPATH=src uvicorn htmltblcsv.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
