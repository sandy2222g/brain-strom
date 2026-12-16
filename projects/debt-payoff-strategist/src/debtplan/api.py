"""FastAPI app for the debt payoff strategist."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from debtplan.core import DebtError, compare, load

ROOT = Path(__file__).resolve().parents[2]


class DebtItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    balance: float = Field(gt=0, allow_inf_nan=False)
    apr: float = Field(ge=0, le=200, allow_inf_nan=False)
    minimum: float = Field(gt=0, allow_inf_nan=False)


class DebtIn(BaseModel):
    budget: float = Field(gt=0, allow_inf_nan=False)
    debts: list[DebtItemIn] = Field(min_length=1, max_length=30)


app = FastAPI(title="Debt Payoff Strategist", version="1.0.0")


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
    except DebtError as err:
        raise HTTPException(500, str(err)) from err


@app.post("/compare")
def run(body: DebtIn) -> dict[str, Any]:
    try:
        return compare([d.model_dump() for d in body.debts], body.budget)
    except (DebtError, KeyError, TypeError, ValueError) as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    index_path = ROOT / "static" / "index.html"
    if not index_path.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(index_path)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
