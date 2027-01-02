# text-extract-regex-valid

Standalone FastAPI microservice and UI for validating regular expressions.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn rxvalid.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /validate` — validate `{"pattern": "..."}`
