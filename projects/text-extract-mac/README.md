# Text Extract MAC Addresses

Extract colon (`00:1a:2b:3c:4d:5e`), hyphen (`00-1A-2B-3C-4D-5E`), and Cisco-dot (`001a.2b3c.4d5e`) MAC addresses from text and normalize them to uppercase colon format (`AA:BB:CC:DD:EE:FF`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extmac.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"macs", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
