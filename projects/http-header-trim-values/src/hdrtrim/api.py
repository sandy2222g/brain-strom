"""FastAPI server for http-header-trim-values."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import trim_header_values

app = FastAPI(title="http-header-trim-values", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class TrimRequest(BaseModel):
    raw_headers: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/trim")
def trim_endpoint(payload: TrimRequest) -> dict:
    return trim_header_values(payload.raw_headers)
