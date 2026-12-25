# Markdown Word Wrap

Wrap Markdown prose paragraphs to a configurable column width while leaving headings (`#`), fenced code blocks (` ``` ` / `~~~`), and table rows (`|`) unwrapped.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn mdwrap.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /wrap` — body `{"markdown_text": "...", "width": 80}` -> `{"output", "width", "lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
