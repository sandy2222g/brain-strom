# HTTP Preference-Applied Diff

Compare RFC 7240 `Prefer` request headers with `Preference-Applied` response headers to see which preferences were honored or ignored.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn prefapp.api:app --reload
```
