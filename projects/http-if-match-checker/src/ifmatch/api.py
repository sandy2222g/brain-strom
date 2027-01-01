"""FastAPI app for HTTP If-Match Checker."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import check_if_match

app = FastAPI(title="HTTP If-Match Checker")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class IfMatchRequest(BaseModel):
    current_etag: str
    if_match: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/check")
def check_endpoint(req: IfMatchRequest) -> dict[str, Any]:
    try:
        return check_if_match(current_etag=req.current_etag, if_match=req.if_match)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
