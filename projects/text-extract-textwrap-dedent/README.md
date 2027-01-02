# text-extract-textwrap-dedent

Standalone FastAPI microservice and UI for dedenting text with `textwrap.dedent`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn twdedent.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /dedent` — dedent `{"text": "..."}`
