from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from mdslugger.core import slugify_headings

app = FastAPI(title="Markdown Heading Slugger")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class SlugifyRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/slugify")
def slugify(payload: SlugifyRequest) -> dict[str, list[dict[str, str]] | int]:
    return slugify_headings(payload.text)
