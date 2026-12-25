# Markdown Slug Checker

Validate internal Markdown anchor links (`[text](#slug)`) against deduplicated GitHub-style heading anchors while ignoring fenced code blocks.

## Run

```bash
PYTHONPATH=src uvicorn mdslugchk.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
