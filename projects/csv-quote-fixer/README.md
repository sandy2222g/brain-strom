# CSV Quote Fixer

Re-quote CSV documents using Python's `csv.QUOTE_MINIMAL`, `csv.QUOTE_ALL`, or `csv.QUOTE_NONNUMERIC`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn csvquote.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /requote` — body `{"csv_text": "...", "mode": "minimal"|"all"|"nonnumeric"}` -> `{"csv", "rows", "mode"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
