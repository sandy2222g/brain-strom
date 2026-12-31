"""FastAPI app for HTTP Critical-CH Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_critical_ch

app = FastAPI(title="HTTP Critical-CH Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class CriticalChRequest(BaseModel):
    hints: list[str]
    accept_ch: list[str] | None = None


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: CriticalChRequest) -> dict[str, Any]:
    try:
        return build_critical_ch(hints=req.hints, accept_ch=req.accept_ch)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
