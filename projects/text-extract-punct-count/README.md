# Text Extract Punctuation Count

Count ASCII punctuation characters (`string.punctuation`) in plain text and report `total`, `by_char`, and `most_common`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn punctcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"total", "by_char", "most_common"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
