"""FastAPI app for the gift budget splitter."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, StrictInt

from giftbudget.core import Gift, GiftError, best_plan, build, equal_share_plan, load

ROOT = Path(__file__).resolve().parents[2]


class GiftIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    price: StrictInt = Field(ge=1, le=2000)
    joy: StrictInt = Field(ge=1, le=10)


class PlanIn(BaseModel):
    budget: StrictInt = Field(ge=1, le=2000)
    people: dict[str, list[GiftIn]]


app = FastAPI(title="Gift Budget Splitter", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/sample")
def sample() -> dict[str, Any]:
    try:
        return load()
    except (GiftError, OSError) as err:
        raise HTTPException(status_code=500, detail=str(err)) from err


def _fmt(plan: tuple[int, int, dict[str, Gift | None]]) -> dict[str, Any]:
    joy, spent, chosen = plan
    return {
        "joy": joy,
        "spent": spent,
        "gifts": {
            n: (None if g is None else {"name": g.name, "price": g.price, "joy": g.joy}) for n, g in chosen.items()
        },
    }


@app.post("/plan")
def plan(body: PlanIn) -> dict[str, Any]:
    try:
        raw_people = {p: [g.model_dump() for g in gs] for p, gs in body.people.items()}
        people = build(raw_people, body.budget)
    except (GiftError, KeyError, ValueError, TypeError) as err:
        raise HTTPException(422, str(err)) from err
    return {"optimal": _fmt(best_plan(people, body.budget)), "equal_share": _fmt(equal_share_plan(people, body.budget))}


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
