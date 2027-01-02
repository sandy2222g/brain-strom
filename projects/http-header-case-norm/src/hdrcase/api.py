"""FastAPI server for http-header-case-norm."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import normalize_header_names

app = FastAPI(title="http-header-case-norm", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class NormalizeRequest(BaseModel):
    raw_headers: str
    style: str = "title"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/normalize")
def normalize(payload: NormalizeRequest) -> dict:
    try:
        return normalize_header_names(raw_headers=payload.raw_headers, style=payload.style)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
