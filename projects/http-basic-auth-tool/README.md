# HTTP Basic Auth Tool

Encode username/password pairs into `Authorization: Basic ...` headers (and `curl -H` flags) or decode headers and tokens back into credentials.

## Run

```bash
PYTHONPATH=src uvicorn basicauth.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
