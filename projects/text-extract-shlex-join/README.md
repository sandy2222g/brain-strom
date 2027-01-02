# text-extract-shlex-join

Standalone FastAPI microservice and UI for joining shell tokens with `shlex.join`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn shxjoin.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /join` — join `{"tokens": ["echo", "hello world"]}`
