from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from latefee.core import FeeError, calculate_late_fee

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Invoice Late Fee Calculator", version="1.0.0")


class FeeIn(BaseModel):
    amount: float = Field(gt=0, allow_inf_nan=False)
    due_date: str
    today: str
    flat_fee: float = Field(default=0.0, ge=0, allow_inf_nan=False)
    annual_rate_pct: float = Field(default=0.0, ge=0, allow_inf_nan=False)
    grace_days: int = Field(default=0, ge=0, le=365)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/late-fee")
def late_fee(body: FeeIn) -> dict[str, Any]:
    try:
        return calculate_late_fee(
            body.amount, body.due_date, body.today, body.flat_fee, body.annual_rate_pct, body.grace_days
        )
    except FeeError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
