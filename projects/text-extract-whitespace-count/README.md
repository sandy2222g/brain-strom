# Text Extract Whitespace Count

Count spaces (` `), tabs (`\t`), newlines (`\n`), and carriage returns (`\r`) in plain text.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn wscnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"total", "spaces", "tabs", "newlines", "carriage_returns"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
