# CSV to JSON Lines

Convert CSV documents into JSON Lines (JSONL / NDJSON), one JSON object per line.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn csv2jsonl.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /convert` — body `{"csv_text": "..."}` -> `{"jsonl", "rows", "columns"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
