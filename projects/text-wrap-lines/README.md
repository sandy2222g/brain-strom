# Text Wrap Lines

Wrap each non-blank line of text independently to a configurable width (10..500) while preserving blank lines.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn wraplines.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /wrap` — body `{"text": "...", "width": 72}` -> `{"output", "width", "original_lines", "output_lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
