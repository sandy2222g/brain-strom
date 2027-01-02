# text-extract-regex-matches

Standalone FastAPI microservice and UI for extracting regex matches from text.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn rxmatch.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /extract` — extract matches with `{"text": "...", "pattern": "...", "ignore_case": false}`
