# Password Entropy Meter

Estimate password character-pool entropy in bits, strength tier, character classes used, and actionable suggestions.

## Run

```bash
PYTHONPATH=src uvicorn pwentropy.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
