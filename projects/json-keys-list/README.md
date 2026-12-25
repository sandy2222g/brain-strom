# JSON Keys & Paths List

Extract all dot-notation paths and unique object keys from any JSON document.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn jkeylist.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /paths` — body `{"raw_json": "...", "include_arrays": true}` -> `{"paths", "unique_keys", "path_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
