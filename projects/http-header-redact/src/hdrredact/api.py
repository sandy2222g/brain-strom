"""FastAPI server for http-header-redact."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import redact_headers

app = FastAPI(title="http-header-redact", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class RedactRequest(BaseModel):
    raw_headers: str
    mask: str = "[REDACTED]"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/redact")
def redact_endpoint(payload: RedactRequest) -> dict:
    return redact_headers(raw_headers=payload.raw_headers, mask=payload.mask)
