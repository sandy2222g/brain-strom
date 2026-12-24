from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from shiftoverlap.core import OverlapError, find_overlap

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Shift Overlap Finder", version="1.0.0")


class MemberIn(BaseModel):
    name: str = Field(min_length=1)
    tz_offset: int = Field(ge=-12, le=14)
    start: int = Field(ge=0, lt=24)
    end: int = Field(gt=0, le=24)


class OverlapIn(BaseModel):
    members: list[MemberIn] = Field(min_length=1)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/overlap")
def overlap(body: OverlapIn) -> dict[str, Any]:
    try:
        return find_overlap([m.model_dump() for m in body.members])
    except OverlapError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
