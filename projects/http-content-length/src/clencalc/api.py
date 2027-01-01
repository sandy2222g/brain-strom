"""FastAPI app for HTTP Content-Length Calculator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import compute_content_length

app = FastAPI(title="HTTP Content-Length Calculator")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class LengthRequest(BaseModel):
    text: str
    encoding: str = "utf-8"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/compute")
def compute_endpoint(req: LengthRequest) -> dict[str, Any]:
    try:
        return compute_content_length(text=req.text, encoding=req.encoding)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
