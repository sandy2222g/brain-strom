from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from worddiff.core import diff_words

app = FastAPI(title="Text Extract Word Diff")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class DiffRequest(BaseModel):
    left: str
    right: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/diff")
def diff(payload: DiffRequest) -> dict[str, Any]:
    return diff_words(payload.left, payload.right)
