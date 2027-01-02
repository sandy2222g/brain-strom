"""FastAPI application for Unicode category analysis."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import unicode_categories

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Unicode Category Analyzer")


class AnalyzeRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/analyze")
def analyze(payload: AnalyzeRequest) -> dict[str, int | dict[str, int]]:
    return unicode_categories(payload.text)
