# IP CIDR Checker

Check whether an IPv4 or IPv6 address matches one or more CIDR blocks, with invalid CIDR reporting.

## Run

```bash
PYTHONPATH=src uvicorn ipcidrchk.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
