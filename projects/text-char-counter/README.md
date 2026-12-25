# Text Character Counter

Count total characters, non-space characters, letters, digits, whitespace, punctuation, case counts, ASCII/non-ASCII counts, lines, and UTF-8 byte length.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn charcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> character breakdown dict

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
