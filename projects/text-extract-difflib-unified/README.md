# text-extract-difflib-unified

Standalone FastAPI microservice and UI for generating unified diffs with `difflib`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn diffuni.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /diff` — generate unified diff for `{"left": "...", "right": "...", "n": 3}`
