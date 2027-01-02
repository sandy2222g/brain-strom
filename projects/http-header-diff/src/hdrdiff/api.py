"""FastAPI server for http-header-diff."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import diff_headers

app = FastAPI(title="http-header-diff", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class DiffRequest(BaseModel):
    left: str
    right: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/diff")
def diff_endpoint(payload: DiffRequest) -> dict:
    return diff_headers(left=payload.left, right=payload.right)
