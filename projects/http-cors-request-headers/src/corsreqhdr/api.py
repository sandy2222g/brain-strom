"""FastAPI server for http-cors-request-headers."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import check_request_headers

app = FastAPI(title="http-cors-request-headers", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class RequestHeadersPayload(BaseModel):
    requested: list[str] = Field(default_factory=list)
    allowed: list[str] = Field(default_factory=list)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/check")
def check(payload: RequestHeadersPayload) -> dict:
    return check_request_headers(requested=payload.requested, allowed=payload.allowed)
