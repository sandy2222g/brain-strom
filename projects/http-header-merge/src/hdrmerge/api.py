"""FastAPI server for http-header-merge."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import merge_headers

app = FastAPI(title="http-header-merge", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class MergeRequest(BaseModel):
    base: str
    override: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/merge")
def merge_endpoint(payload: MergeRequest) -> dict:
    return merge_headers(base=payload.base, override=payload.override)
