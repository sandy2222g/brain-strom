"""FastAPI application for text indenting."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import indent_text

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Text Indenter")


class IndentRequest(BaseModel):
    text: str
    prefix: str = "    "


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/indent")
def indent(payload: IndentRequest) -> dict[str, str | int]:
    return indent_text(payload.text, prefix=payload.prefix)
