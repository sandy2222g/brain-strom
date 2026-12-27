# Markdown Frontmatter Parser

Parse simple YAML-like frontmatter blocks (`--- ... ---`) from Markdown documents into structured JSON metadata and body content.

## Run

```bash
PYTHONPATH=src uvicorn mdfront.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
