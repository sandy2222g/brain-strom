# Text Extract First & Last Lines

Extract the first `n` lines (`head`) and last `n` lines (`tail`) from multiline text.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn firstlast.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /slice` — body `{"text": "...", "n": 3}` -> `{"head": [...], "tail": [...], "total_lines": int}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
