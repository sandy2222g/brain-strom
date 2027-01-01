"""FastAPI server for http-cache-age-left."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import compute_freshness

app = FastAPI(title="http-cache-age-left", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class FreshnessRequest(BaseModel):
    max_age: int
    age: int = 0
    s_maxage: int | None = None
    shared_cache: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/compute")
def compute(payload: FreshnessRequest) -> dict:
    try:
        return compute_freshness(
            max_age=payload.max_age,
            age=payload.age,
            s_maxage=payload.s_maxage,
            shared_cache=payload.shared_cache,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
