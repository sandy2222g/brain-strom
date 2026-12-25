"""FastAPI app for HTTP Query Diff."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import diff_queries

app = FastAPI(title="HTTP Query Diff")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class DiffRequest(BaseModel):
    left_url: str
    right_url: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/diff")
def diff_endpoint(req: DiffRequest) -> dict[str, Any]:
    return diff_queries(left_url=req.left_url, right_url=req.right_url)
