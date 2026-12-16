"""FastAPI app for Regex NFA Visualizer."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from regexnfa.core import RegexError, trace_match

ROOT = Path(__file__).resolve().parents[2]

PRESETS = [
    {"label": "a(b|c)*d", "pattern": "a(b|c)*d", "text": "abcbcd"},
    {"label": "(0|1)+", "pattern": "(0|1)+", "text": "10110"},
    {"label": "colou?r", "pattern": "colou?r", "text": "color"},
]


class MatchIn(BaseModel):
    pattern: str = Field(min_length=1, max_length=120)
    text: str = Field(default="", max_length=200)


app = FastAPI(title="Regex NFA Visualizer", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/presets")
def presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/match")
def match(body: MatchIn) -> dict[str, Any]:
    try:
        return trace_match(body.pattern, body.text)
    except RegexError as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    p = ROOT / "static" / "index.html"
    if not p.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(p)
