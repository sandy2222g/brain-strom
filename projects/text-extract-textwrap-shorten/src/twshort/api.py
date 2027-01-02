"""FastAPI application for text shortening."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import shorten_text

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Text Shortener")


class ShortenRequest(BaseModel):
    text: str
    width: int = 80
    placeholder: str = "..."


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/shorten")
def shorten(payload: ShortenRequest) -> dict[str, str | bool | int]:
    try:
        return shorten_text(
            payload.text,
            width=payload.width,
            placeholder=payload.placeholder,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
