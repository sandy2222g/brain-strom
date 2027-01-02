# text-extract-url-quote

Standalone FastAPI microservice and UI for percent-encoding URL components.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn urlquote.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /quote` — encode `{"text": "a b/c", "safe": ""}`
