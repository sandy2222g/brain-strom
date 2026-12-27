# INI Config Linter

Validate and lint INI configuration text with strict duplicate detection, empty-section/empty-value warnings, and JSON preview.

## Run

```bash
PYTHONPATH=src uvicorn inilint.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
