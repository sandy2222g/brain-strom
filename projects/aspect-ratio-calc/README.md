# Aspect Ratio Calculator

Simplify pixel dimensions to their exact aspect ratio, compute CSS `aspect-ratio` values, and calculate proportional resize dimensions.

## Run

```bash
PYTHONPATH=src uvicorn aspectcalc.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
