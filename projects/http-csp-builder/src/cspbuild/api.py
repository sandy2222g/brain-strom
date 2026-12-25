"""FastAPI app for HTTP CSP Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_csp

app = FastAPI(title="HTTP CSP Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class CspRequest(BaseModel):
    directives: dict[str, list[str]]
    report_only: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: CspRequest) -> dict[str, Any]:
    try:
        return build_csp(directives=req.directives, report_only=req.report_only)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
