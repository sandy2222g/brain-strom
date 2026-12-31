# HTTP Reporting-Endpoints Builder

Build and validate HTTP `Reporting-Endpoints` response headers.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn rptend.api:app --reload
```
