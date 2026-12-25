from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from csvdrop.core import drop_columns

app = FastAPI(title="CSV Column Dropper")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class DropRequest(BaseModel):
    csv_text: str
    columns: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/drop")
def drop(payload: DropRequest) -> dict[str, Any]:
    try:
        return drop_columns(payload.csv_text, payload.columns)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
