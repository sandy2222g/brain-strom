# text-extract-textwrap-indent

Standalone FastAPI microservice and UI for indenting text with `textwrap.indent`.

## Usage

```powershell
$env:PYTHONPATH="src"
uvicorn twindent.api:app --reload
```

## Endpoints

- `GET /health` — service health check
- `GET /` — standalone web UI
- `POST /indent` — indent `{"text": "...", "prefix": "    "}`
