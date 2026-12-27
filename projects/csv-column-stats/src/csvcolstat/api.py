"""FastAPI app for CSV Column Stats."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import column_stats

app = FastAPI(title="CSV Column Stats")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class StatsRequest(BaseModel):
    csv_text: str
    column: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/stats")
def stats_endpoint(req: StatsRequest) -> dict[str, Any]:
    try:
        return column_stats(csv_text=req.csv_text, column=req.column)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
