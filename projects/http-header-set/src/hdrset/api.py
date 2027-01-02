"""FastAPI server for http-header-set."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import set_header

app = FastAPI(title="http-header-set", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class SetHeaderRequest(BaseModel):
    raw_headers: str
    name: str
    value: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/set")
def set_endpoint(payload: SetHeaderRequest) -> dict:
    try:
        return set_header(raw_headers=payload.raw_headers, name=payload.name, value=payload.value)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
