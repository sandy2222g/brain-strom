"""FastAPI app for HTTP Content-Language Parser."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import parse_content_language

app = FastAPI(title="HTTP Content-Language Parser")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ContentLanguageRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/parse")
def parse_endpoint(req: ContentLanguageRequest) -> dict[str, Any]:
    try:
        return parse_content_language(req.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
