# String Mask Redactor

Redact email addresses, IPv4 addresses, and common API tokens (`sk-...`, `ghp_...`, `Bearer ...`) from logs or text snippets before sharing.

## Run

```bash
PYTHONPATH=src uvicorn strmask.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
