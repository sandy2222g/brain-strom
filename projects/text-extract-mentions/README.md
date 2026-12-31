# Text Extract Mentions

Extract `@username` mentions from plain text while ignoring email addresses like `alice@example.com`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extmention.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "lowercase": false, "unique": true}` -> `{"mentions", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
