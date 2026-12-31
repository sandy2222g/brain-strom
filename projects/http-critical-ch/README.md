# HTTP Critical-CH Builder

Build HTTP `Critical-CH` response headers and warn when critical hints are missing from `Accept-CH`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn critch.api:app --reload
```
