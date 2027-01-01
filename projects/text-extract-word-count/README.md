# Text Extract Word Frequency Count

Count word frequencies in plain text (case-insensitive) and return the top `top_n` words sorted by count descending then word ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn txtwcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "...", "top_n": 10}` -> `{"items": [{"word", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
