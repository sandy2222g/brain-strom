"""FastAPI app for HTTP Content-MD5 Calculator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import compute_content_md5

app = FastAPI(title="HTTP Content-MD5 Calculator")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class Md5Request(BaseModel):
    content: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/compute")
def compute_endpoint(req: Md5Request) -> dict[str, Any]:
    return compute_content_md5(req.content)
