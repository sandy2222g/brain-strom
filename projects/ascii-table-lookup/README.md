# ASCII Table Lookup

Lookup ASCII code points (`0`–`127`) and inspect text character-by-character across decimal, hex, octal, and binary representations.

## Run

```bash
PYTHONPATH=src uvicorn asciitbl.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
