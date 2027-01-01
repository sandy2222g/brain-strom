# Text Extract Digit Count

Count occurrences of each ASCII digit (`0`–`9`) in plain text and report `total`, `by_digit`, and `most_common`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn digitcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"total", "by_digit", "most_common"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
