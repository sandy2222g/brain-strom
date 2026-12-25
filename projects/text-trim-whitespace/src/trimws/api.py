from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from trimws.core import clean_whitespace

app = FastAPI(title="Text Trim Whitespace")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CleanRequest(BaseModel):
    text: str
    trim_lines: bool = True
    collapse_spaces: bool = False
    collapse_blanks: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/clean")
def clean(payload: CleanRequest) -> dict[str, str | int]:
    return clean_whitespace(
        payload.text,
        trim_lines=payload.trim_lines,
        collapse_spaces=payload.collapse_spaces,
        collapse_blanks=payload.collapse_blanks,
    )
