"""FastAPI app for the bill timing planner."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from billtime.core import BillError, balances, load, shortfalls, suggest_moves

ROOT = Path(__file__).resolve().parents[2]


class EntryIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    day: int = Field(ge=1, le=62)
    amount: float = Field(ge=0, allow_inf_nan=False)


class MonthIn(BaseModel):
    days: int = Field(ge=1, le=62)
    opening_balance: float = Field(allow_inf_nan=False)
    income: list[EntryIn] = Field(max_length=200)
    bills: list[EntryIn] = Field(max_length=200)


app = FastAPI(title="Bill Timing Planner", version="1.0.0")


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
    except BillError as err:
        raise HTTPException(500, str(err)) from err


@app.post("/check")
def check(body: MonthIn) -> dict[str, Any]:
    month = body.model_dump()
    try:
        series = balances(month)
        fix = suggest_moves(month)
    except (BillError, KeyError, ValueError, TypeError) as err:
        raise HTTPException(422, str(err)) from err
    return {"balances": series, "shortfalls": shortfalls(series), "fix": fix}


@app.get("/")
def index() -> FileResponse:
    index_path = ROOT / "static" / "index.html"
    if not index_path.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(index_path)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
