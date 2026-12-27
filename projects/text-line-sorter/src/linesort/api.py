"""FastAPI app for Text Line Sorter."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import sort_lines

app = FastAPI(title="Text Line Sorter")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class SortRequest(BaseModel):
    text: str
    mode: str = "alpha"
    reverse: bool = False
    unique: bool = False
    ignore_case: bool = True
    drop_blank: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/sort")
def sort_endpoint(req: SortRequest) -> dict[str, Any]:
    try:
        return sort_lines(
            text=req.text,
            mode=req.mode,
            reverse=req.reverse,
            unique=req.unique,
            ignore_case=req.ignore_case,
            drop_blank=req.drop_blank,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
