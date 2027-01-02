# text-extract-shlex-quote

Standalone FastAPI microservice and UI for shell-escaping strings with `shlex.quote`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn shxquote.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /quote` — quote `{"text": "hello world"}`
