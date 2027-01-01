"""FastAPI app for HTTP If-Range Checker."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import check_if_range

app = FastAPI(title="HTTP If-Range Checker")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class IfRangeRequest(BaseModel):
    if_range: str
    current_etag: str = ""
    last_modified: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/check")
def check_endpoint(req: IfRangeRequest) -> dict[str, Any]:
    try:
        return check_if_range(
            if_range=req.if_range,
            current_etag=req.current_etag,
            last_modified=req.last_modified,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
