# text-extract-glob-match

Standalone FastAPI microservice and UI for matching lines against a glob pattern.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn globmatch.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /match` — match `{"lines": [...], "pattern": "*.py"}`
