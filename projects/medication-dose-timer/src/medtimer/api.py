"""FastAPI app for the medication dose timer. Not medical advice."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from medtimer.core import DoseError, Medicine, Store, as_utc, log_dose, seed_demo, status

ROOT = Path(__file__).resolve().parents[2]


class MedIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    min_interval_h: float = Field(gt=0, le=72, allow_inf_nan=False)
    max_per_24h: int = Field(ge=1, le=24)


class DoseIn(BaseModel):
    at: str | None = None


def parse_time(text: str) -> datetime:
    try:
        return as_utc(datetime.fromisoformat(text.replace("Z", "+00:00")))
    except (ValueError, DoseError) as err:
        raise HTTPException(422, f"invalid timestamp: {err}") from err


def medicine_view(med: Medicine) -> dict[str, Any]:
    return {
        "id": med.id,
        "name": med.name,
        "min_interval_h": med.min_interval_h,
        "max_per_24h": med.max_per_24h,
        "doses": [d.isoformat() for d in med.doses],
    }


def find(store: Store, mid: int) -> Medicine:
    med = store.get(mid)
    if med is None:
        raise HTTPException(404, "no such medicine")
    return med


store = Store()
seed_demo(store, datetime.now(timezone.utc))

app = FastAPI(title="Medication Dose Timer", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/medicines")
def list_medicines() -> list[dict[str, Any]]:
    return [medicine_view(m) for m in store.all()]


@app.post("/api/medicines")
def add_medicine(body: MedIn) -> dict[str, Any]:
    try:
        med = store.add(body.name, body.min_interval_h, body.max_per_24h)
    except DoseError as err:
        raise HTTPException(422, str(err)) from err
    return medicine_view(med)


@app.post("/api/medicines/{mid}/doses")
def add_dose(mid: int, body: DoseIn) -> dict[str, Any]:
    med = find(store, mid)
    now = datetime.now(timezone.utc)
    when = parse_time(body.at) if body.at else now
    try:
        warnings = log_dose(med, when, now)
    except DoseError as err:
        raise HTTPException(422, str(err)) from err
    return {"dose": when.isoformat(), "warnings": warnings}


@app.get("/api/medicines/{mid}/status")
def medicine_status(mid: int, now: str | None = None) -> dict[str, Any]:
    med = find(store, mid)
    at = parse_time(now) if now else datetime.now(timezone.utc)
    result = status(med, at)
    window_start = at.timestamp() - 24 * 3600
    result["doses"] = [d.isoformat() for d in med.doses if d.timestamp() > window_start and d <= at]
    return result


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
