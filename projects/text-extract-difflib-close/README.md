# text-extract-difflib-close

Standalone FastAPI microservice and UI for finding close string matches with `difflib`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn diffclose.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /match` — find close matches for `{"word": "...", "candidates": [...], "n": 3, "cutoff": 0.6}`
