# Markdown Callout Builder

Generate GitHub-Flavored Markdown alert blockquotes (`[!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]`, `[!CAUTION]`) with optional titles and multi-line bodies.

## Run

```bash
PYTHONPATH=src uvicorn mdcallout.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
