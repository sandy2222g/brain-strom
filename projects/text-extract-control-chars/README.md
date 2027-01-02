# Text Extract Control Characters

Detect ASCII control characters (`ord(c) < 32` excluding `\t`, `\n`, `\r`, plus DEL `127`) in plain text and return a cleaned `stripped` version.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn ctrlchk.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /check` — body `{"text": "..."}` -> `{"clean", "count", "codes", "stripped"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
