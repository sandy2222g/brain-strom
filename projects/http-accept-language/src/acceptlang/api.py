"""FastAPI app for HTTP Accept-Language Negotiator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import negotiate_language

app = FastAPI(title="HTTP Accept-Language Negotiator")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class NegotiateRequest(BaseModel):
    header: str
    available: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/negotiate")
def negotiate_endpoint(req: NegotiateRequest) -> dict[str, Any]:
    try:
        return negotiate_language(header=req.header, available=req.available)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
