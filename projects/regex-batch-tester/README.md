# Regex Batch Tester

Test a regular expression against multiple lines at once, with support for `ignore_case`, `full_match`, and capture group inspection.

## Run

```bash
PYTHONPATH=src uvicorn regexbatch.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
