"""FastAPI app for HTTP Retry Status Checker."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import should_retry_status

app = FastAPI(title="HTTP Retry Status Checker")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class RetryStatusRequest(BaseModel):
    status: int
    method: str = "GET"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/check")
def check_endpoint(req: RetryStatusRequest) -> dict[str, Any]:
    try:
        return should_retry_status(status=req.status, method=req.method)
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
