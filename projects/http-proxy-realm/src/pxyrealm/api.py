"""FastAPI server for http-proxy-realm."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import build_proxy_challenge

app = FastAPI(title="http-proxy-realm", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ProxyRealmRequest(BaseModel):
    realm: str
    scheme: str = "Basic"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/build")
def build(payload: ProxyRealmRequest) -> dict:
    try:
        return build_proxy_challenge(realm=payload.realm, scheme=payload.scheme)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
