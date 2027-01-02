# text-extract-regex-groups

Standalone FastAPI microservice and UI for extracting regex capture groups from text.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn rxgroups.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /extract` — extract capture groups with `{"text": "...", "pattern": "..."}`
