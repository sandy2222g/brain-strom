# Text Extract Unique Lines

Deduplicate lines in multiline text while preserving first-seen order, with options to ignore case and drop blank lines.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn uniqlines.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /unique` — body `{"text": "...", "ignore_case": false, "drop_blank": true}` -> `{"output", "original_count", "unique_count", "removed_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
