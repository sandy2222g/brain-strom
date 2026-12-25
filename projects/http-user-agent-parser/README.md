# HTTP User-Agent Parser

Parse HTTP `User-Agent` strings to identify browser, version, operating system, device class (`mobile`, `tablet`, `desktop`, `bot`), and bot status.

## Run

```bash
PYTHONPATH=src uvicorn uaparse.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
