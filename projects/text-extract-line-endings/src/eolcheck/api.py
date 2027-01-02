"""FastAPI application for line ending detection."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import detect_line_endings

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Line Endings Detector")


class DetectRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/detect")
def detect(payload: DetectRequest) -> dict[str, int | str]:
    return detect_line_endings(payload.text)
