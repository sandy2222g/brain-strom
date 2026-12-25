"""FastAPI app for JSON Merge Patch."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import apply_merge_patch

app = FastAPI(title="JSON Merge Patch")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ApplyRequest(BaseModel):
    target: Any
    patch: Any


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/apply")
def apply_endpoint(req: ApplyRequest) -> dict[str, Any]:
    return {"result": apply_merge_patch(req.target, req.patch)}
