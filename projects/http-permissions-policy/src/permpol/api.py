"""FastAPI app for HTTP Permissions-Policy Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_permissions_policy

app = FastAPI(title="HTTP Permissions-Policy Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class PolicyRequest(BaseModel):
    features: dict[str, str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: PolicyRequest) -> dict[str, Any]:
    try:
        return build_permissions_policy(req.features)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
