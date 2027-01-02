# text-extract-textwrap-wrap

Standalone FastAPI microservice and UI for wrapping text into lines with `textwrap.wrap`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn twwrap.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /wrap` — wrap `{"text": "...", "width": 70}`
