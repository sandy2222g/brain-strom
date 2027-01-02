# text-extract-textwrap-shorten

Standalone FastAPI microservice and UI for shortening text with `textwrap.shorten`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn twshort.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /shorten` — shorten `{"text": "...", "width": 80, "placeholder": "..."}`
