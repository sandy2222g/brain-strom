"""FastAPI server for http-header-rename."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import rename_header

app = FastAPI(title="http-header-rename", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class RenameRequest(BaseModel):
    raw_headers: str
    old_name: str
    new_name: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/rename")
def rename_endpoint(payload: RenameRequest) -> dict:
    try:
        return rename_header(
            raw_headers=payload.raw_headers,
            old_name=payload.old_name,
            new_name=payload.new_name,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
