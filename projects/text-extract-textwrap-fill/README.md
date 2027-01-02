# text-extract-textwrap-fill

Standalone FastAPI microservice and UI for wrapping text with `textwrap.fill`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn twfill.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /fill` — wrap `{"text": "...", "width": 70}`
