# text-extract-unicode-blocks

Standalone FastAPI microservice and UI for counting Unicode general categories in text.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn unicat.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /analyze` — analyze Unicode categories in `{"text": "..."}`
