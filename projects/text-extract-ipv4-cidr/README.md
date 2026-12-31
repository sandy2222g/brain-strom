# Text Extract IPv4 CIDR Blocks

Extract IPv4 CIDR blocks (`a.b.c.d/p`) from text, validated and normalized with `ipaddress.IPv4Network(..., strict=False)`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extcidr.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"cidrs", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
