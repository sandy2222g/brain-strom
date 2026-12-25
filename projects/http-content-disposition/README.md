# HTTP Content-Disposition Builder

Generate RFC 6266 `Content-Disposition` headers with ASCII fallback and `filename*=UTF-8''...` encoding for non-ASCII filenames.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn cdisp.api:app --reload
```
