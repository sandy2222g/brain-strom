# Base64 Codec Studio

Encode and decode text using `base64`, `base64url` (with unpadded decode support), and `hex`.

## Run

```bash
PYTHONPATH=src uvicorn b64studio.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
