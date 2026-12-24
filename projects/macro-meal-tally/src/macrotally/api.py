"""FastAPI app for the macro tally."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .core import MACROS, DayLog, TallyError, load_foods, search

ROOT = Path(__file__).resolve().parents[2]
FOODS = load_foods()
LOG = DayLog(FOODS)


class ItemIn(BaseModel):
    meal: str = Field(min_length=1, max_length=20)
    food_id: str = Field(min_length=1, max_length=60)
    grams: float = Field(gt=0, le=5000, allow_inf_nan=False)


class TargetsIn(BaseModel):
    kcal: float = Field(gt=0, le=10000, allow_inf_nan=False)
    protein_g: float = Field(gt=0, le=10000, allow_inf_nan=False)
    carb_g: float = Field(gt=0, le=10000, allow_inf_nan=False)
    fat_g: float = Field(gt=0, le=10000, allow_inf_nan=False)


app = FastAPI(title="Macro Tally", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/foods")
def foods(q: str = Query("", max_length=60)) -> dict[str, Any]:
    return {"foods": [{"id": f.id, "name": f.name, "category": f.category, "kcal": f.kcal,
                       "protein_g": f.protein_g, "carb_g": f.carb_g, "fat_g": f.fat_g}
                      for f in search(FOODS, q)]}


@app.post("/api/day/items")
def add_item(body: ItemIn) -> dict[str, Any]:
    try:
        return LOG.add(body.meal, body.food_id, body.grams)
    except TallyError as err:
        raise HTTPException(422, str(err)) from err


@app.delete("/api/day/items/{item_id}")
def delete_item(item_id: int) -> dict[str, int]:
    if not LOG.remove(item_id):
        raise HTTPException(404, "no such item")
    return {"removed": item_id}


@app.get("/api/day")
def day() -> dict[str, Any]:
    return LOG.view()


@app.put("/api/targets")
def targets(body: TargetsIn) -> dict[str, float]:
    try:
        LOG.set_targets(body.model_dump())
    except TallyError as err:
        raise HTTPException(422, str(err)) from err
    return {m: LOG.targets[m] for m in MACROS}


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
