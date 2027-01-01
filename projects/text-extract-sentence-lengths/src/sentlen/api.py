from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from sentlen.core import analyze_sentence_lengths

app = FastAPI(title="Text Extract Sentence Lengths")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class AnalyzeRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/analyze")
def analyze(payload: AnalyzeRequest) -> dict[str, Any]:
    return analyze_sentence_lengths(payload.text)
