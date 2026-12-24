# CSV Column Profiler

Profile CSV text to inspect column types, null counts, unique counts, and numeric stats.

## Run

```bash
PYTHONPATH=src uvicorn csvprof.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
