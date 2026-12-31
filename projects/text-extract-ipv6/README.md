# Text Extract IPv6 Addresses

Extract valid IPv6 addresses from plain text (validated with `ipaddress.IPv6Address`) and normalize them to RFC 5952 compressed form.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extipv6.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"ips", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
