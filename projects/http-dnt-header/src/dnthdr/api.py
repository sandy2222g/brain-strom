"""FastAPI app for HTTP DNT Header Parser."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import parse_dnt

app = FastAPI(title="HTTP DNT Header Parser")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class DntRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/parse")
def parse_endpoint(req: DntRequest) -> dict[str, Any]:
    try:
        return parse_dnt(req.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
