from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from cableplan.core import CableError, plan_cable

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Cable Length Planner", version="1.0.0")


class SegIn(BaseModel):
    len: float = Field(gt=0, allow_inf_nan=False)
    bends: int = Field(default=0, ge=0)


class PlanIn(BaseModel):
    segments: list[SegIn] = Field(min_length=1)
    slack_pct: float = Field(default=10.0, ge=0, allow_inf_nan=False)
    waste_pct: float = Field(default=5.0, ge=0, allow_inf_nan=False)
    bend_allowance: float = Field(default=0.25, ge=0, allow_inf_nan=False)
    spool_len: float = Field(default=50.0, gt=0, allow_inf_nan=False)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/plan")
def run_plan(body: PlanIn) -> dict[str, Any]:
    try:
        return plan_cable(
            [s.model_dump() for s in body.segments],
            body.slack_pct,
            body.waste_pct,
            body.bend_allowance,
            body.spool_len,
        )
    except CableError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
