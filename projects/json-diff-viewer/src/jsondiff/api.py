from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from jsondiff.core import diff_json

app = FastAPI(title="JSON Diff Viewer")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class DiffRequest(BaseModel):
    left: Any
    right: Any


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/diff")
def diff_endpoint(payload: DiffRequest) -> dict:
    return diff_json(payload.left, payload.right)
