"""FastAPI app for the bag weight balancer."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from bagbalance.core import BagError, alternate, balance, load, over_limit

ROOT = Path(__file__).resolve().parents[2]


class ItemIn(BaseModel):
    name: str = Field(min_length=1)
    g: int = Field(gt=0, le=100_000)


class BalanceIn(BaseModel):
    items: list[ItemIn] = Field(min_length=2, max_length=60)
    bag_limit_g: int = Field(default=23000, ge=1)


app = FastAPI(title="Bag Weight Balancer", version="1.0.0")


@lru_cache(maxsize=1)
def _cached_load() -> dict[str, Any]:
    return load()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/sample")
def sample() -> dict[str, Any]:
    try:
        return _cached_load()
    except BagError as err:
        raise HTTPException(500, str(err)) from err


@app.post("/balance")
def make_balance(body: BalanceIn) -> dict[str, Any]:
    try:
        raw_items = [item.model_dump() for item in body.items]
        best, alt = balance(raw_items), alternate(raw_items)
        return {
            "best": best,
            "alternating": alt,
            "best_over_limit": over_limit(best, body.bag_limit_g),
            "alternating_over_limit": over_limit(alt, body.bag_limit_g),
        }
    except (BagError, KeyError, ValueError, TypeError) as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    html = ROOT / "static" / "index.html"
    if not html.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(html)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
