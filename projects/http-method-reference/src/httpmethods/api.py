"""FastAPI app for HTTP Method Reference."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from .core import list_methods, lookup_method

app = FastAPI(title="HTTP Method Reference")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/methods")
def methods_list() -> dict[str, list[dict[str, Any]]]:
    return {"methods": list_methods()}


@app.get("/methods/{name}")
def method_detail(name: str) -> dict[str, Any]:
    try:
        return lookup_method(name)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
