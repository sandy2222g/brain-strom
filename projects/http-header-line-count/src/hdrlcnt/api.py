"""FastAPI server for http-header-line-count."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import count_header_lines

app = FastAPI(title="http-header-line-count", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CountRequest(BaseModel):
    raw_headers: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/count")
def count_endpoint(payload: CountRequest) -> dict:
    return count_header_lines(payload.raw_headers)
