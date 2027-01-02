# text-extract-line-endings

Standalone FastAPI microservice and UI for detecting line endings (`CRLF`, `LF`, `CR`) in text.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn eolcheck.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /detect` — detect line endings in `{"text": "..."}`
