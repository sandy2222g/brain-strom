"""FastAPI app for HTTP Content-Encoding Parser."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import parse_content_encoding

app = FastAPI(title="HTTP Content-Encoding Parser")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ContentEncodingRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/parse")
def parse_endpoint(req: ContentEncodingRequest) -> dict[str, Any]:
    try:
        return parse_content_encoding(req.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
