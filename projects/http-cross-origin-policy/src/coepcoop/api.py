"""FastAPI app for HTTP Cross-Origin Isolation Policy Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_isolation_headers

app = FastAPI(title="HTTP Cross-Origin Isolation Policy Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class IsolationRequest(BaseModel):
    coep: str = "require-corp"
    coop: str = "same-origin"
    corp: str = "same-origin"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: IsolationRequest) -> dict[str, Any]:
    try:
        return build_isolation_headers(coep=req.coep, coop=req.coop, corp=req.corp)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
