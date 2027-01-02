"""FastAPI server for http-cors-max-age."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import build_max_age

app = FastAPI(title="http-cors-max-age", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class MaxAgeRequest(BaseModel):
    seconds: int
    browser_cap: int = 86400


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/build")
def build(payload: MaxAgeRequest) -> dict:
    try:
        return build_max_age(seconds=payload.seconds, browser_cap=payload.browser_cap)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
