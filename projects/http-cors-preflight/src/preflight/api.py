"""FastAPI server for http-cors-preflight."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import check_preflight

app = FastAPI(title="http-cors-preflight", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class PreflightRequest(BaseModel):
    method: str
    origin: str
    allowed_origins: list[str] = Field(default_factory=list)
    allowed_methods: list[str] = Field(default_factory=list)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/check")
def check(payload: PreflightRequest) -> dict:
    try:
        return check_preflight(
            method=payload.method,
            origin=payload.origin,
            allowed_origins=payload.allowed_origins,
            allowed_methods=payload.allowed_methods,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
