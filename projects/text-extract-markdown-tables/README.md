# Text Extract Markdown Tables

Extract GitHub Flavored Markdown (GFM) pipe tables (header row, separator row, and data rows) from plain Markdown text.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extmdtbl.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "..."}` -> `{"tables": [{"rows", "cols", "markdown"}], "count": int}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
