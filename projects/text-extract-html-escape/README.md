# text-extract-html-escape

Standalone FastAPI microservice and UI for escaping HTML with `html.escape`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn htmlesc.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /escape` — escape `{"text": "<b>hi</b>", "quote": true}`
