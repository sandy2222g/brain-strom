# Text Collapse Blanks

Collapse consecutive blank lines in multiline text to at most `max_consecutive` blank lines.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn cblanks.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /collapse` — body `{"text": "...", "max_consecutive": 1}` -> `{"output", "removed_lines", "original_lines", "output_lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
