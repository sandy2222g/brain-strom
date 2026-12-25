# JSON to TypeScript

Infer TypeScript `interface` definitions from sample JSON payloads using only the Python standard library.

## Run

```bash
PYTHONPATH=src uvicorn json2ts.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
