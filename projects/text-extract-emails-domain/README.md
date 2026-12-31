# Text Extract Emails by Domain

Extract email addresses from plain text and group unique lowercased addresses by sorted domain name.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn emaildom.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /group` — body `{"text": "..."}` -> `{"domains": {domain: [...]}, "domain_count", "email_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
