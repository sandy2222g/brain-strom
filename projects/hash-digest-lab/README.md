# Hash Digest Lab

Compute `md5`, `sha1`, `sha256`, `sha512`, and `blake2b` digests and verify expected hex hashes using constant-time comparison.

## Run

```bash
PYTHONPATH=src uvicorn hashdigest.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
