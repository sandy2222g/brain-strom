# HTTP CORS Header Builder

Generate valid HTTP CORS response headers with automatic `Vary: Origin` handling and browser-safety validation (e.g., rejecting `Access-Control-Allow-Credentials: true` with wildcard origin `*`).

## Run

```bash
PYTHONPATH=src uvicorn corsbuild.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
