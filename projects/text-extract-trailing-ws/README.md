# Text Extract Trailing Whitespace

Detect lines ending with trailing spaces or tabs and report `ok`, `count`, and 1-based line numbers.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn trailws.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /check` — body `{"text": "..."}` -> `{"ok", "count", "lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
