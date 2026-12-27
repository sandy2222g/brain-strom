"""FastAPI app for HTTP Date Header Generator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_date_headers

app = FastAPI(title="HTTP Date Header Generator")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class BuildRequest(BaseModel):
    now_iso: str | None = None
    max_age_seconds: int = 3600


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: BuildRequest) -> dict[str, Any]:
    try:
        return build_date_headers(now_iso=req.now_iso, max_age_seconds=req.max_age_seconds)
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
