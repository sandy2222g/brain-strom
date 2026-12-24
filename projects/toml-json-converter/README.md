# TOML to JSON Converter

Convert TOML documents to formatted JSON using Python's built-in `tomllib`.

## Run

```bash
PYTHONPATH=src uvicorn tomljson.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
