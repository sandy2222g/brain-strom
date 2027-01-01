"""FastAPI app for HTTP If-Unmodified-Since Checker."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import check_unmodified

app = FastAPI(title="HTTP If-Unmodified-Since Checker")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class CheckRequest(BaseModel):
    last_modified: str
    if_unmodified_since: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/check")
def check_endpoint(req: CheckRequest) -> dict[str, Any]:
    try:
        return check_unmodified(
            last_modified=req.last_modified,
            if_unmodified_since=req.if_unmodified_since,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
