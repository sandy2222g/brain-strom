# Text Extract Character Frequency

Compute character frequencies in plain text and return the top `top_n` characters sorted by count descending then character ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn charfreq.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /analyze` — body `{"text": "...", "top_n": 10, "ignore_whitespace": true}` -> `{"items": [{"char", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
