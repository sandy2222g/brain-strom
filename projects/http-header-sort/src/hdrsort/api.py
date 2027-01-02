"""FastAPI server for http-header-sort."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import sort_headers

app = FastAPI(title="http-header-sort", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class SortRequest(BaseModel):
    raw_headers: str
    reverse: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/sort")
def sort_endpoint(payload: SortRequest) -> dict:
    return sort_headers(raw_headers=payload.raw_headers, reverse=payload.reverse)
