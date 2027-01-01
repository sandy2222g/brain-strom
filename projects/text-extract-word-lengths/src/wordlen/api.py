from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from wordlen.core import word_length_histogram

app = FastAPI(title="Text Extract Word Lengths")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class HistogramRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/histogram")
def histogram(payload: HistogramRequest) -> dict[str, Any]:
    return word_length_histogram(payload.text)
