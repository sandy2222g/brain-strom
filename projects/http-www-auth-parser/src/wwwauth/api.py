"""FastAPI app for HTTP WWW-Authenticate Parser."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import parse_www_auth

app = FastAPI(title="HTTP WWW-Authenticate Parser")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class WwwAuthRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/parse")
def parse_endpoint(req: WwwAuthRequest) -> dict[str, Any]:
    try:
        return parse_www_auth(req.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
