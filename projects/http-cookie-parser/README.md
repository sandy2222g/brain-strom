# HTTP Cookie Parser

Parse HTTP `Cookie` and `Set-Cookie` headers into structured pairs, attributes, and security warnings (`Secure`, `HttpOnly`).

## Run

```bash
PYTHONPATH=src uvicorn cookieparse.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
