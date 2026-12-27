from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from fundrunway.core import RunwayError, compute_runway

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Emergency Fund Runway", version="1.0.0")


class RunwayIn(BaseModel):
    savings: float = Field(ge=0, allow_inf_nan=False)
    monthly_costs: list[float] = Field(min_length=1)
    cuts: list[float] = Field(default_factory=list)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/runway")
def runway(body: RunwayIn) -> dict[str, Any]:
    try:
        return compute_runway(body.savings, body.monthly_costs, body.cuts)
    except RunwayError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
