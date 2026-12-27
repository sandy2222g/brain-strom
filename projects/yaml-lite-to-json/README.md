# YAML Lite to JSON

Convert simple YAML documents (indented mappings, nested mappings, block lists, inline lists, scalars, comments) to formatted JSON using only the Python standard library.

## Run

```bash
PYTHONPATH=src uvicorn yamllite.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
