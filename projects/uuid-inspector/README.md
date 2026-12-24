# UUID Inspector

Inspect UUID fields (version, variant, hex, URN, integer) and generate batches of UUIDv4 strings.

## Run

```bash
PYTHONPATH=src uvicorn uuidinsp.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
