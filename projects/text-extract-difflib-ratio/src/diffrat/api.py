"""FastAPI application for similarity ratio calculation."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import similarity_ratio

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Similarity Ratio")


class RatioRequest(BaseModel):
    left: str
    right: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/ratio")
def ratio(payload: RatioRequest) -> dict[str, float | bool]:
    return similarity_ratio(payload.left, payload.right)
