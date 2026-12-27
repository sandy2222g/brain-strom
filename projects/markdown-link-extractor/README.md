# Markdown Link Extractor

Extract inline links `[text](url)`, inline images `![alt](url)`, and bare URLs from Markdown text, with kind classification and duplicate detection.

## Run

```bash
PYTHONPATH=src uvicorn mdlinks.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
