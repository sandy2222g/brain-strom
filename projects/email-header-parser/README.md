# Email Header Parser

Parse raw RFC 5322 email headers using Python's `email.parser.HeaderParser` to inspect key fields, `Received` hops, and authentication results.

## Run

```bash
PYTHONPATH=src uvicorn emailhdr.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
