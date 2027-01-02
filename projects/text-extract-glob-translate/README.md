# text-extract-glob-translate

Standalone FastAPI microservice and UI for translating glob patterns to regex.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn globtrans.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /translate` — translate `{"pattern": "*.py"}`
