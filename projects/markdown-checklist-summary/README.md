# Markdown Checklist Summary

Parse `- [ ]`, `- [x]`, `- [X]`, `* [ ]`, and `* [x]` task items from Markdown and report completion progress.

## Run

```bash
PYTHONPATH=src uvicorn mdcheck.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
