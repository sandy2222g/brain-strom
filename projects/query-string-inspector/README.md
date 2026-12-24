# Query String Inspector

Inspect, sort, detect duplicates, and normalize URL query strings or bare query inputs.

## Run

```bash
PYTHONPATH=src uvicorn qsinspect.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
