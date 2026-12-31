"""FastAPI app for HTTP From Header Validator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import validate_from_header

app = FastAPI(title="HTTP From Header Validator")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class FromRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/validate")
def validate_endpoint(req: FromRequest) -> dict[str, Any]:
    try:
        return validate_from_header(req.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
