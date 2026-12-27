from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from contrastchk.core import contrast_ratio

app = FastAPI(title="Color Contrast Checker")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class CheckRequest(BaseModel):
    fg: str
    bg: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/check")
def check_endpoint(payload: CheckRequest) -> dict:
    try:
        return contrast_ratio(payload.fg, payload.bg)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
