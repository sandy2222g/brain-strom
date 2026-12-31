# Text Extract IPv4 Addresses

Extract valid IPv4 addresses from plain text (validated with `ipaddress.IPv4Address`), optionally deduplicating and reporting how many are private.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extip.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"ips", "count", "private_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
