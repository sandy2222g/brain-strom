from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from cidrcalc.core import CidrError, describe_cidr

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="CIDR Subnet Calculator", version="1.0.0")


class CidrIn(BaseModel):
    cidr: str = Field(min_length=1, max_length=32)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/subnet")
def subnet(body: CidrIn) -> dict[str, Any]:
    try:
        return describe_cidr(body.cidr)
    except CidrError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
