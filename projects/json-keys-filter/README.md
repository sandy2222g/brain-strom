# JSON Keys Filter

Filter a JSON object by including or excluding a list of keys.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn jkeyfilt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /filter` — body `{"data": {...}, "keys": ["a"], "mode": "include"|"exclude"}` -> `{"result", "kept", "removed"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
