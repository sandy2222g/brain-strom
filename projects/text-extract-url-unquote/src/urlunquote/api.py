"""FastAPI application for URL component unquoting."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import unquote_url_part

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="URL Unquoter")


class UnquoteRequest(BaseModel):
    text: str
    plus: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/unquote")
def unquote_endpoint(payload: UnquoteRequest) -> dict[str, str | bool]:
    return unquote_url_part(payload.text, plus=payload.plus)
