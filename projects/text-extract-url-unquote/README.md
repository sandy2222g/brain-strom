# text-extract-url-unquote

Standalone FastAPI microservice and UI for decoding percent-encoded URL components.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn urlunquote.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /unquote` — decode `{"text": "a%20b+c", "plus": false}`
