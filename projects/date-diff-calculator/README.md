# Date Diff Calculator

Calculate calendar days, weeks, business days (Mon–Fri), weekend days, and hours between any two ISO dates.

## Run

```bash
PYTHONPATH=src uvicorn datediff.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
