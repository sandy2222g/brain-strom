from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from epochstudio.core import from_epoch, from_iso

app = FastAPI(title="Unix Timestamp Studio")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class EpochRequest(BaseModel):
    value: float
    unit: str = "auto"


class IsoRequest(BaseModel):
    iso_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/from-epoch")
def from_epoch_endpoint(payload: EpochRequest) -> dict:
    try:
        return from_epoch(payload.value, unit=payload.unit)
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/from-iso")
def from_iso_endpoint(payload: IsoRequest) -> dict:
    try:
        return from_iso(payload.iso_text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
