"""FastAPI server for http-header-filter."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import filter_headers

app = FastAPI(title="http-header-filter", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class FilterRequest(BaseModel):
    raw_headers: str
    names: list[str] = Field(default_factory=list)
    mode: str = "include"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/filter")
def filter_endpoint(payload: FilterRequest) -> dict:
    try:
        return filter_headers(
            raw_headers=payload.raw_headers,
            names=payload.names,
            mode=payload.mode,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
