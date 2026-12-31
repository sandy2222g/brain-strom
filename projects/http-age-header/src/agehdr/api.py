"""FastAPI app for HTTP Age Header Freshness Calculator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import compute_age

app = FastAPI(title="HTTP Age Header Freshness Calculator")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class AgeRequest(BaseModel):
    age_seconds: int
    max_age_seconds: int


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/compute")
def compute_endpoint(req: AgeRequest) -> dict[str, Any]:
    try:
        return compute_age(age_seconds=req.age_seconds, max_age_seconds=req.max_age_seconds)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
