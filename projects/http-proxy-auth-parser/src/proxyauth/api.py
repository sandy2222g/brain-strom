"""FastAPI app for HTTP Proxy-Authenticate Parser."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import parse_proxy_auth

app = FastAPI(title="HTTP Proxy-Authenticate Parser")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ProxyAuthRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/parse")
def parse_endpoint(req: ProxyAuthRequest) -> dict[str, Any]:
    try:
        return parse_proxy_auth(req.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
