# HTTP Content-MD5 Calculator

Compute HTTP `Content-MD5` base64 and hex MD5 digests for UTF-8 content.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn cmd5tool.api:app --reload
```
