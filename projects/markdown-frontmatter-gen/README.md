# Markdown Frontmatter Generator

Generate clean YAML frontmatter blocks (`--- ... ---`) for Markdown posts and documentation with automatic quoting for special characters.

## Run

```bash
PYTHONPATH=src uvicorn mdfmgen.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
