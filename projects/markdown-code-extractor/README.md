# Markdown Code Extractor

Extract fenced code blocks (`` ``` `` and `~~~`) from Markdown documents, with optional case-insensitive language filtering and line counts.

## Run

```bash
PYTHONPATH=src uvicorn mdcode.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
