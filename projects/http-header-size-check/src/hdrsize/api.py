"""FastAPI server for http-header-size-check."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import check_header_size

app = FastAPI(title="http-header-size-check", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class HeaderSizeRequest(BaseModel):
    raw_headers: str
    limit_bytes: int = 8192


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/check")
def check(payload: HeaderSizeRequest) -> dict:
    try:
        return check_header_size(
            raw_headers=payload.raw_headers,
            limit_bytes=payload.limit_bytes,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
