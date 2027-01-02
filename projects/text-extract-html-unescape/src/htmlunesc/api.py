"""FastAPI application for HTML unescaping."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import unescape_html

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="HTML Unescaper")


class UnescapeRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/unescape")
def unescape(payload: UnescapeRequest) -> dict[str, str | bool]:
    return unescape_html(payload.text)
