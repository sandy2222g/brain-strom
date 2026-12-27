from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from cutlist.core import CutError, pack_cuts

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Stock Sizes Cutlist", version="1.0.0")


class PackIn(BaseModel):
    stock_lengths: list[float] = Field(min_length=1)
    cuts: list[float] = Field(min_length=1)
    kerf: float = Field(default=0.0, ge=0, allow_inf_nan=False)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/pack")
def pack(body: PackIn) -> dict[str, Any]:
    try:
        return pack_cuts(body.stock_lengths, body.cuts, body.kerf)
    except CutError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
