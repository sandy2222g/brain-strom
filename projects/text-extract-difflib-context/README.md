# text-extract-difflib-context

Standalone FastAPI microservice and UI for generating context diffs with `difflib`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn diffctx.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /diff` — generate context diff for `{"left": "...", "right": "...", "n": 3}`
