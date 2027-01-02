# text-extract-html-unescape

Standalone FastAPI microservice and UI for unescaping HTML entities with `html.unescape`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn htmlunesc.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /unescape` — unescape `{"text": "&lt;b&gt;hi&lt;/b&gt;"}`
