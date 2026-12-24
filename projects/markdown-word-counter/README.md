# Markdown Word Counter

Count prose words in Markdown documents by stripping fenced code blocks, inline code, link/image URLs, HTML tags, and syntax markers.

## Run

```bash
PYTHONPATH=src uvicorn mdwords.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
