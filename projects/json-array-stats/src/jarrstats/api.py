from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from jarrstats.core import compute_stats

app = FastAPI(title="JSON Array Stats")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class StatsRequest(BaseModel):
    values: list[Any]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/stats")
def stats_endpoint(payload: StatsRequest) -> dict:
    try:
        return compute_stats(payload.values)
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
