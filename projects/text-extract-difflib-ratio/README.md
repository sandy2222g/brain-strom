# text-extract-difflib-ratio

Standalone FastAPI microservice and UI for computing string similarity ratio with `difflib`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn diffrat.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /ratio` — compute similarity for `{"left": "...", "right": "..."}`
