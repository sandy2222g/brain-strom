from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from gearratio.core import GearError, ratio_matrix

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Gear Ratio Explorer", version="1.0.0")


class GearIn(BaseModel):
    chainrings: list[int] = Field(min_length=1)
    cogs: list[int] = Field(min_length=1)
    wheel_mm: float = Field(default=2105.0, gt=0, allow_inf_nan=False)
    cadence: float = Field(default=90.0, gt=0, allow_inf_nan=False)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/ratios")
def ratios(body: GearIn) -> dict[str, Any]:
    try:
        return ratio_matrix(body.chainrings, body.cogs, body.wheel_mm, body.cadence)
    except GearError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
