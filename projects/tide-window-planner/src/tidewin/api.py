from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from tidewin.core import TideError, find_windows

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Tide Window Planner", version="1.0.0")


class PtIn(BaseModel):
    time: float = Field(allow_inf_nan=False)
    height: float = Field(allow_inf_nan=False)


class WinIn(BaseModel):
    points: list[PtIn] = Field(min_length=2)
    min_depth: float = Field(allow_inf_nan=False)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/window")
def window(body: WinIn) -> dict[str, Any]:
    try:
        return find_windows([p.model_dump() for p in body.points], body.min_depth)
    except TideError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
