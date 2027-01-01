"""FastAPI app for HTTP Digest Header Calculator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import compute_digest_header

app = FastAPI(title="HTTP Digest Header Calculator")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class DigestRequest(BaseModel):
    content: str
    algorithm: str = "sha-256"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/compute")
def compute_endpoint(req: DigestRequest) -> dict[str, Any]:
    try:
        return compute_digest_header(content=req.content, algorithm=req.algorithm)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
