# Text Extract Dates

Extract valid ISO-8601 calendar dates (`YYYY-MM-DD`, validated with `datetime.date.fromisoformat`) from plain text.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extdate.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"dates", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
