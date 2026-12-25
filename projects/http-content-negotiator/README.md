# HTTP Content Negotiator

Parse HTTP `Accept` headers with `;q=` quality weights and select the best matching media type from an available list using specificity tie-breaking.

## Run

```bash
PYTHONPATH=src uvicorn httpneg.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
