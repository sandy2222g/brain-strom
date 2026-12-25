"""FastAPI app for JSON Escape String."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import escape_json_string

app = FastAPI(title="JSON Escape String")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class EscapeRequest(BaseModel):
    text: str
    include_quotes: bool = True
    ensure_ascii: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/escape")
def escape_endpoint(req: EscapeRequest) -> dict[str, Any]:
    return escape_json_string(
        text=req.text,
        include_quotes=req.include_quotes,
        ensure_ascii=req.ensure_ascii,
    )
