from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from sentsplit.core import split_sentences

app = FastAPI(title="Text Sentence Splitter")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class SplitRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/split")
def split(payload: SplitRequest) -> dict[str, int | float | list[str]]:
    return split_sentences(payload.text)
