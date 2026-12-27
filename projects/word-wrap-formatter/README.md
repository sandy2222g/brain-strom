# Word Wrap Formatter

Wrap multi-paragraph text to a target column width using Python's `textwrap.fill`, with optional line prefix and long-word breaking.

## Run

```bash
PYTHONPATH=src uvicorn wordwrap.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
