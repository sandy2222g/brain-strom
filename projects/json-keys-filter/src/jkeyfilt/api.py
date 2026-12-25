from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from jkeyfilt.core import filter_keys

app = FastAPI(title="JSON Keys Filter")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class FilterRequest(BaseModel):
    data: dict[str, Any]
    keys: list[str]
    mode: str = "include"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/filter")
def apply_filter(payload: FilterRequest) -> dict[str, Any]:
    try:
        return filter_keys(payload.data, payload.keys, mode=payload.mode)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
