"""FastAPI application for Type Inference Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, TypeCheckError, infer_source

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Type Inference Studio", version="1.0.0")


class InferRequest(BaseModel):
    source: str


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/infer")
def infer_endpoint(req: InferRequest) -> dict[str, Any]:
    try:
        return infer_source(req.source)
    except TypeCheckError as exc:
        return {
            "ast": None,
            "inferred_type": None,
            "substitution": {},
            "env": {},
            "trace": [],
            "diagnostics": [{"message": str(exc)}],
        }
