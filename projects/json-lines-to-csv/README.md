# JSON Lines to CSV

Convert JSON Lines (JSONL / NDJSON) objects into CSV with unioned headers in first-seen order.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn jsonl2csv.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /convert` — body `{"raw_text": "<jsonl>"}` -> `{"csv", "rows", "columns"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
