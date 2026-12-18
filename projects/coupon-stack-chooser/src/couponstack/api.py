"""FastAPI app for the coupon stack chooser."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any, Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from couponstack.core import CouponError, compare, load

ROOT = Path(__file__).resolve().parents[2]


class CouponIn(BaseModel):
    code: str = Field(min_length=1, max_length=30)
    kind: Literal["percent", "fixed", "shipping"]
    value: float = Field(ge=0, allow_inf_nan=False)
    min_spend: float = Field(ge=0, allow_inf_nan=False)
    group: str = Field(min_length=1, max_length=30)
    max_off: float | None = Field(default=None, ge=0, allow_inf_nan=False)


class In(BaseModel):
    subtotal: float = Field(ge=0, allow_inf_nan=False)
    shipping: float = Field(ge=0, allow_inf_nan=False)
    coupons: list[CouponIn] = Field(max_length=14)


app = FastAPI(title="Coupon Stack Chooser", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=1)
def _sample_cache() -> dict[str, Any]:
    return load()


@app.get("/sample")
def sample() -> dict[str, Any]:
    try:
        return _sample_cache()
    except CouponError as err:
        raise HTTPException(500, str(err)) from err


@app.post("/choose")
def run(body: In) -> dict[str, Any]:
    try:
        return compare(body.subtotal, body.shipping, [cp.model_dump() for cp in body.coupons])
    except (CouponError, KeyError, TypeError, ValueError) as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    index_path = ROOT / "static" / "index.html"
    if not index_path.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(index_path)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
