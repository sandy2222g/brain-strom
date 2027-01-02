"""FastAPI application for HTML escaping."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import escape_html

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="HTML Escaper")


class EscapeRequest(BaseModel):
    text: str
    quote: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/escape")
def escape(payload: EscapeRequest) -> dict[str, str | bool]:
    return escape_html(payload.text, quote=payload.quote)
