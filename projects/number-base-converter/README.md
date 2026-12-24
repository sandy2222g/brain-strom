# Number Base Converter

Convert integers between any radix from base 2 to base 36, with binary, octal, decimal, and hex views.

## Run

```bash
PYTHONPATH=src uvicorn numbase.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
