"""FastAPI app for HTTP Strict-Transport-Security Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import PRELOAD_MIN_MAX_AGE, build_hsts

app = FastAPI(title="HTTP Strict-Transport-Security Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class HstsRequest(BaseModel):
    max_age: int = PRELOAD_MIN_MAX_AGE
    include_subdomains: bool = True
    preload: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: HstsRequest) -> dict[str, Any]:
    try:
        return build_hsts(
            max_age=req.max_age,
            include_subdomains=req.include_subdomains,
            preload=req.preload,
        )
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
