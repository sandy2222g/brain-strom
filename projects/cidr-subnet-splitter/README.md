# CIDR Subnet Splitter

Split an IPv4 or IPv6 CIDR block into smaller equal-sized subnets (capped at 256 subnets per request).

## Run

```bash
PYTHONPATH=src uvicorn cidrsplit.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
