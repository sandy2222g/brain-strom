# Text Extract IPv6 Count

Extract valid IPv6 addresses from logs or text (validated with `ipaddress.IPv6Address`), normalize to compressed form, and count occurrences sorted by frequency descending then IP ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn ipv6cnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"ip", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
