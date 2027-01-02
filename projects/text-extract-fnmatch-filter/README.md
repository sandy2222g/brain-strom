# text-extract-fnmatch-filter

Standalone FastAPI microservice and UI for filtering lines with `fnmatch` glob patterns.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn fnmfilt.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /filter` — filter `{"lines": [...], "pattern": "*.py", "invert": false}`
