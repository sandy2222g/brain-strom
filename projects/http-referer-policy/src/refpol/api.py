"""FastAPI app for HTTP Referrer-Policy Reference."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from .core import list_policies, lookup_policy

app = FastAPI(title="HTTP Referrer-Policy Reference")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/policies")
def policies_list() -> dict[str, list[dict[str, Any]]]:
    return {"policies": list_policies()}


@app.get("/policies/{name}")
def policy_detail(name: str) -> dict[str, Any]:
    try:
        return lookup_policy(name)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
