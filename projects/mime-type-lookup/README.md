# MIME Type Lookup

Lookup MIME types from filenames or extensions, and reverse-lookup extensions from MIME types using Python's `mimetypes` module.

## Run

```bash
PYTHONPATH=src uvicorn mimelookup.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
