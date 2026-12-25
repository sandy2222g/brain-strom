# Markdown Footnote Checker

Validate Markdown footnote references (`[^id]`) and definitions (`[^id]: ...`) while ignoring fenced code blocks.

## Run

```bash
PYTHONPATH=src uvicorn mdfncheck.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
