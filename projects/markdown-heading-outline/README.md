# Markdown Heading Outline

Extract ATX headings (`#`–`######`) from Markdown while ignoring fenced code blocks, generating deduplicated GitHub-style anchors and a Markdown table of contents.

## Run

```bash
PYTHONPATH=src uvicorn mdoutline.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
