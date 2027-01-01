"""FastAPI app for HTTP Want-Digest Negotiator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import negotiate_digest

app = FastAPI(title="HTTP Want-Digest Negotiator")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class NegotiateRequest(BaseModel):
    header: str
    supported: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/negotiate")
def negotiate_endpoint(req: NegotiateRequest) -> dict[str, Any]:
    try:
        return negotiate_digest(header=req.header, supported=req.supported)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
