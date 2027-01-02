# text-extract-shlex-split

Standalone FastAPI microservice and UI for splitting shell commands with `shlex.split`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn shxsplit.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /split` — split `{"command": "..."}`
