# Text Extract Date Count

Extract valid ISO-8601 calendar dates (`YYYY-MM-DD`, validated with `datetime.date.fromisoformat`) from plain text and count occurrences sorted by frequency descending then date ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn datecnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"date", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
