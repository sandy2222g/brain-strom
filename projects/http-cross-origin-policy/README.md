# HTTP Cross-Origin Isolation Policy Builder

Build `Cross-Origin-Embedder-Policy` (COEP), `Cross-Origin-Opener-Policy` (COOP), and `Cross-Origin-Resource-Policy` (CORP) headers and check `crossOriginIsolated` eligibility.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn coepcoop.api:app --reload
```
