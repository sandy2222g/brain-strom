"""FastAPI server for http-header-unquote."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import unquote_header_param

app = FastAPI(title="http-header-unquote", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class UnquoteRequest(BaseModel):
    value: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/unquote")
def unquote_endpoint(payload: UnquoteRequest) -> dict:
    return unquote_header_param(payload.value)
