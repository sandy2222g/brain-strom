# Text Trim Whitespace

Clean up multiline text by trimming lines, collapsing repeated spaces, and collapsing consecutive blank lines.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn trimws.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /clean` — body `{"text": "...", "trim_lines": true, "collapse_spaces": false, "collapse_blanks": true}` -> `{"output", "original_chars", "cleaned_chars", "removed_chars"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
