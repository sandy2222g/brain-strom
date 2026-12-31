"""FastAPI app for HTTP Preference-Applied Diff."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import diff_preferences

app = FastAPI(title="HTTP Preference-Applied Diff")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class DiffRequest(BaseModel):
    requested: str
    applied: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/diff")
def diff_endpoint(req: DiffRequest) -> dict[str, Any]:
    try:
        return diff_preferences(requested=req.requested, applied=req.applied)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
