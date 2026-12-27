# IPv4 Range Expander

Summarize arbitrary IPv4 start/end address ranges into minimal CIDR blocks.

## Run

```bash
PYTHONPATH=src uvicorn ipv4exp.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
