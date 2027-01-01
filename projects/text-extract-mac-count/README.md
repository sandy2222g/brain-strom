# Text Extract MAC Count

Extract colon, hyphen, and Cisco-dot MAC addresses from logs or text, normalize to uppercase colon format (`AA:BB:CC:DD:EE:FF`), and count occurrences sorted by frequency descending then MAC ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn maccnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"mac", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
