# MAC Address Inspector

Normalize MAC addresses across colon, hyphen, Cisco dot, and bare hex formats and inspect OUI, multicast, locally administered, and broadcast flags.

## Run

```bash
PYTHONPATH=src uvicorn macinsp.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
