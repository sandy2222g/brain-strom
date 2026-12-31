# Text Extract IPv4 Private/Public Partition

Extract unique valid IPv4 addresses from plain text and partition them into `private` and `public` lists using Python's `ipaddress.IPv4Address`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn ipv4priv.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /partition` — body `{"text": "..."}` -> `{"private", "public", "total"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
