from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from mdstripfm.core import strip_frontmatter

app = FastAPI(title="Markdown Strip Frontmatter")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class StripRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/strip")
def strip(payload: StripRequest) -> dict[str, str | bool | int]:
    return strip_frontmatter(payload.text)
