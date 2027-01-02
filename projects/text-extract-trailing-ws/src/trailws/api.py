from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from trailws.core import check_trailing_whitespace

app = FastAPI(title="Text Extract Trailing Whitespace")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CheckRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/check")
def check(payload: CheckRequest) -> dict[str, Any]:
    return check_trailing_whitespace(payload.text)
