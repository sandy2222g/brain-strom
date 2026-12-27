# IP Version Classifier

Inspect IPv4 and IPv6 addresses using Python's `ipaddress` module, reporting version, exploded form, reverse DNS pointer, and scope flags.

## Run

```bash
PYTHONPATH=src uvicorn ipclassify.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
