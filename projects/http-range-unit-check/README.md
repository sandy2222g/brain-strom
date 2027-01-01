# HTTP Range Unit Checker

Extract and validate the unit from an HTTP `Range` request header (`bytes=...` vs custom units).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn runitchk.api:app --reload
```
