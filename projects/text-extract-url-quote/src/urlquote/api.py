"""FastAPI application for URL component quoting."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import quote_url_part

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="URL Quoter")


class QuoteRequest(BaseModel):
    text: str
    safe: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/quote")
def quote(payload: QuoteRequest) -> dict[str, str | bool]:
    return quote_url_part(payload.text, safe=payload.safe)
