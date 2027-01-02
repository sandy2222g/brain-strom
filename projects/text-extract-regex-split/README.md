# text-extract-regex-split

Standalone FastAPI microservice and UI for splitting text with a regular expression.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn rxsplit.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /split` — split text with `{"text": "...", "pattern": "...", "maxsplit": 0}`
