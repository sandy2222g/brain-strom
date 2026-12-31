# Text Extract Markdown Images

Extract inline Markdown images (`![alt](url)`) from text.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extmdimgs.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "..."}` -> `{"images": [{"alt", "url"}], "count": int}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
