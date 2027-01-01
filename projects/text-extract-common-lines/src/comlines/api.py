from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from comlines.core import compare_lines

app = FastAPI(title="Text Extract Common Lines")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CompareRequest(BaseModel):
    left: str
    right: str
    ignore_case: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/compare")
def compare(payload: CompareRequest) -> dict[str, Any]:
    return compare_lines(payload.left, payload.right, ignore_case=payload.ignore_case)
