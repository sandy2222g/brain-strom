"""FastAPI app for HTTP Via Header Parser."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import parse_via

app = FastAPI(title="HTTP Via Header Parser")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ViaRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/parse")
def parse_endpoint(req: ViaRequest) -> dict[str, Any]:
    try:
        return parse_via(req.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
