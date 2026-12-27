# Text Reverse Tool

Reverse text by `chars`, `words`, or `lines`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn txtrev.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /reverse` — body `{"text": "...", "mode": "chars"|"words"|"lines"}` -> `{"output", "mode", "length"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
