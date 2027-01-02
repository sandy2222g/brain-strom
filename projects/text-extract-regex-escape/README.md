# text-extract-regex-escape

Standalone FastAPI microservice and UI for escaping regex metacharacters in text.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn rxesc.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /escape` — escape regex characters in `{"text": "..."}`
