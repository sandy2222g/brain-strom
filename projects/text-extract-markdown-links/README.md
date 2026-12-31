# Text Extract Markdown Links

Extract inline Markdown links (`[label](url)`) from text while excluding images (`![alt](url)`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extmdlinks.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "..."}` -> `{"links": [{"label", "url"}], "count": int}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
