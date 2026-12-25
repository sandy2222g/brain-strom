from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from linenum.core import number_lines

app = FastAPI(title="Text Line Numberer")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class NumberRequest(BaseModel):
    text: str
    start: int = 1
    separator: str = ": "
    pad: bool = True
    skip_blank: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/number")
def number(payload: NumberRequest) -> dict[str, str | int]:
    return number_lines(
        payload.text,
        start=payload.start,
        separator=payload.separator,
        pad=payload.pad,
        skip_blank=payload.skip_blank,
    )
