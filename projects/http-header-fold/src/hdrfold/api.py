"""FastAPI server for http-header-fold."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import fold_header

app = FastAPI(title="http-header-fold", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class FoldRequest(BaseModel):
    name: str
    value: str
    width: int = 78


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/fold")
def fold_endpoint(payload: FoldRequest) -> dict:
    try:
        return fold_header(name=payload.name, value=payload.value, width=payload.width)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
