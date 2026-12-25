# CSV to JSON Array

Convert CSV text into a JSON array of objects using Python's `csv.DictReader`, with optional type inference (`int`, `float`, `bool`, `null`).

## Run

```bash
PYTHONPATH=src uvicorn csv2json.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
