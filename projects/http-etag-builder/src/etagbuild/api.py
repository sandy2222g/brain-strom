"""FastAPI app for HTTP ETag Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_etag

app = FastAPI(title="HTTP ETag Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class EtagRequest(BaseModel):
    content: str
    weak: bool = False
    algorithm: str = "sha256"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: EtagRequest) -> dict[str, Any]:
    try:
        return build_etag(content=req.content, weak=req.weak, algorithm=req.algorithm)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
