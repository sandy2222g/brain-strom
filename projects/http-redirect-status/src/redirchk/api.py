"""FastAPI app for HTTP Redirect Status Checker."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import check_redirect

app = FastAPI(title="HTTP Redirect Status Checker")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class RedirectRequest(BaseModel):
    status: int


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/check")
def check_endpoint(req: RedirectRequest) -> dict[str, Any]:
    try:
        return check_redirect(req.status)
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
