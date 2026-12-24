from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from aspectcalc.core import compute_ratio

app = FastAPI(title="Aspect Ratio Calculator")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ComputeRequest(BaseModel):
    width: int
    height: int
    target_width: int | None = None
    target_height: int | None = None


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/compute")
def compute_endpoint(payload: ComputeRequest) -> dict:
    try:
        return compute_ratio(
            payload.width,
            payload.height,
            target_width=payload.target_width,
            target_height=payload.target_height,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
