# HTTP Want-Digest Negotiator

Parse HTTP `Want-Digest` headers with quality weights and pick the best supported digest algorithm.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn wantdig.api:app --reload
```
