# text-extract-regex-replace

Standalone FastAPI microservice and UI for replacing regex matches in text.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn rxrepl.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /replace` — replace matches with `{"text": "...", "pattern": "...", "replacement": "", "ignore_case": false}`
