"""FastAPI app for HTTP Accept-CH Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_accept_ch

app = FastAPI(title="HTTP Accept-CH Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class AcceptChRequest(BaseModel):
    hints: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: AcceptChRequest) -> dict[str, Any]:
    try:
        return build_accept_ch(req.hints)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
