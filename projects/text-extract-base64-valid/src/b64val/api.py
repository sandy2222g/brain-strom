"""FastAPI application for Base64 validation."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import is_valid_base64

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Base64 Validator")


class CheckRequest(BaseModel):
    text: str
    urlsafe: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/check")
def check(payload: CheckRequest) -> dict[str, bool | int | str | None]:
    return is_valid_base64(payload.text, urlsafe=payload.urlsafe)
