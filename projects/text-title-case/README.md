# Text Title Case

Convert text to smart Title Case while keeping short interior minor words (`a`, `an`, `the`, `and`, `or`, `but`, `in`, `on`, `at`, `to`, `for`, `of`) lowercase unless they are the first or last word.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn titlecase.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /convert` — body `{"text": "..."}` -> `{"output", "word_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
