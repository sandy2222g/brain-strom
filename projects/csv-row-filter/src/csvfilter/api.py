"""FastAPI app for CSV Row Filter."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import filter_csv

app = FastAPI(title="CSV Row Filter")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class FilterRequest(BaseModel):
    csv_text: str
    column: str
    op: str
    value: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/filter")
def filter_endpoint(req: FilterRequest) -> dict[str, Any]:
    try:
        return filter_csv(
            csv_text=req.csv_text,
            column=req.column,
            op=req.op,
            value=req.value,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
