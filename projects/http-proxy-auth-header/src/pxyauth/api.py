"""FastAPI app for HTTP Proxy-Authorization Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_proxy_auth

app = FastAPI(title="HTTP Proxy-Authorization Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ProxyAuthRequest(BaseModel):
    username: str
    password: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: ProxyAuthRequest) -> dict[str, Any]:
    try:
        return build_proxy_auth(username=req.username, password=req.password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
