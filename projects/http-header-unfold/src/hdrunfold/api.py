"""FastAPI server for http-header-unfold."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import unfold_headers

app = FastAPI(title="http-header-unfold", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class UnfoldRequest(BaseModel):
    raw_headers: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/unfold")
def unfold_endpoint(payload: UnfoldRequest) -> dict:
    return unfold_headers(payload.raw_headers)
