# CSV Row Slice

Slice CSV data rows by `offset` and `limit` while always preserving the header row.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn csvslice.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /slice` — body `{"csv_text": "...", "offset": 0, "limit": 10}` -> `{"csv", "total_data_rows", "returned_rows", "offset", "limit"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
