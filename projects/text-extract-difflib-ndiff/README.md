# text-extract-difflib-ndiff

Standalone FastAPI microservice and UI for generating `difflib.ndiff` comparisons.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn diffnd.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /diff` — generate ndiff for `{"left": "...", "right": "..."}`
