# Text Extract Final Newline Check

Check whether text ends with a single trailing newline (`\n`), count trailing newlines, detect trailing `\r\n`, and return a normalized `fixed` string.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn finnewline.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /check` — body `{"text": "..."}` -> `{"has_final_newline", "trailing_newlines", "ends_with_crlf", "fixed"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
