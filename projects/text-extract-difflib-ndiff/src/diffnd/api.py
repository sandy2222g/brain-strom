"""FastAPI application for ndiff comparisons."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import ndiff_text

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="ndiff Comparator")


class DiffRequest(BaseModel):
    left: str
    right: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/diff")
def diff(payload: DiffRequest) -> dict[str, str | int]:
    return ndiff_text(payload.left, payload.right)
