"""FastAPI server for http-cors-allow-headers."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import build_allow_headers

app = FastAPI(title="http-cors-allow-headers", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class AllowHeadersRequest(BaseModel):
    headers: list[str] = Field(default_factory=list)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/build")
def build(payload: AllowHeadersRequest) -> dict:
    try:
        return build_allow_headers(payload.headers)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
