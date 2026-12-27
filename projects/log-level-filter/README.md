# Log Level Filter

Filter multiline logs by minimum severity level (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`) and optional substring query, with per-level count summaries.

## Run

```bash
PYTHONPATH=src uvicorn logfilter.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
