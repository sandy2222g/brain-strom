"""FastAPI app for JSON Keys Sorter."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import sort_json_keys

app = FastAPI(title="JSON Keys Sorter")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class SortRequest(BaseModel):
    raw_json: str
    reverse: bool = False
    drop_nulls: bool = False
    indent: int = 2


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/sort")
def sort_endpoint(req: SortRequest) -> dict[str, Any]:
    try:
        return sort_json_keys(
            raw_json=req.raw_json,
            reverse=req.reverse,
            drop_nulls=req.drop_nulls,
            indent=req.indent,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
