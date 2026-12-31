"""FastAPI app for HTTP Range Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_content_range

app = FastAPI(title="HTTP Range Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class RangeRequest(BaseModel):
    start: int
    end: int
    total: int | None = None
    unit: str = "bytes"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: RangeRequest) -> dict[str, Any]:
    try:
        return build_content_range(
            start=req.start,
            end=req.end,
            total=req.total,
            unit=req.unit,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
