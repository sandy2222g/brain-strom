from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from presuf.core import wrap_lines

app = FastAPI(title="Text Prefix & Suffix Tool")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class WrapRequest(BaseModel):
    text: str
    prefix: str = ""
    suffix: str = ""
    skip_blank: bool = True
    trim: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/wrap")
def wrap(payload: WrapRequest) -> dict[str, str | int]:
    return wrap_lines(
        payload.text,
        prefix=payload.prefix,
        suffix=payload.suffix,
        skip_blank=payload.skip_blank,
        trim=payload.trim,
    )
