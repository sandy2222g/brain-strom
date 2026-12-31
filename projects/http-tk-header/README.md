# HTTP Tk Header Parser

Parse W3C HTTP `Tk` (Tracking Status) response header codes (`!`, `?`, `G`, `N`, `T`, `C`, `P`, `D`, `U`, `X`).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn tkhdr.api:app --reload
```
