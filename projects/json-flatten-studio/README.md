# JSON Flatten Studio

Flatten nested JSON objects and arrays into dot-separated keys, and unflatten them back into nested dictionaries.

## Run

```bash
PYTHONPATH=src uvicorn jsonflat.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
