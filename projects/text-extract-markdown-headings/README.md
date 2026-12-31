# Text Extract Markdown Headings

Extract ATX Markdown headings (`#` through `######`) filtered by `min_level` and `max_level`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extmdhead.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "min_level": 1, "max_level": 6}` -> `{"headings": [{"level", "text"}], "count": int}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
