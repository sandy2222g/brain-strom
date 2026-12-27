from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel

from mdbadge.core import render_badge_svg

app = FastAPI(title="Markdown Badge Maker")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class BadgeRequest(BaseModel):
    label: str
    message: str
    color: str = "blue"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/badge")
def badge_endpoint(payload: BadgeRequest) -> dict:
    try:
        return render_badge_svg(payload.label, payload.message, color=payload.color)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/badge.svg")
def badge_svg_endpoint(label: str, message: str, color: str = "blue") -> Response:
    try:
        data = render_badge_svg(label, message, color=color)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return Response(content=data["svg"], media_type="image/svg+xml")
