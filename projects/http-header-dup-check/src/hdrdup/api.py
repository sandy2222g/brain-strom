"""FastAPI server for http-header-dup-check."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import check_duplicate_headers

app = FastAPI(title="http-header-dup-check", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class DupCheckRequest(BaseModel):
    raw_headers: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/check")
def check(payload: DupCheckRequest) -> dict:
    return check_duplicate_headers(payload.raw_headers)
