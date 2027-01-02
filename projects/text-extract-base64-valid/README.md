# text-extract-base64-valid

Standalone FastAPI microservice and UI for validating Base64 strings.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn b64val.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /check` — validate `{"text": "aGVsbG8=", "urlsafe": false}`
