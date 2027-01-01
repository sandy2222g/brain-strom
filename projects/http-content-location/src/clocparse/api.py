"""FastAPI app for HTTP Content-Location Resolver."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import resolve_content_location

app = FastAPI(title="HTTP Content-Location Resolver")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ResolveRequest(BaseModel):
    request_url: str
    content_location: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/resolve")
def resolve_endpoint(req: ResolveRequest) -> dict[str, Any]:
    try:
        return resolve_content_location(
            request_url=req.request_url,
            content_location=req.content_location,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
