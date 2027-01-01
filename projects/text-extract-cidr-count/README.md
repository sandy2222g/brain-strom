# Text Extract CIDR Count

Extract valid IPv4 CIDR blocks from plain text (normalized with `ipaddress.IPv4Network(..., strict=False)`) and count occurrences sorted by frequency descending then CIDR ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn cidrcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"cidr", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
