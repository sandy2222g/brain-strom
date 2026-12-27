from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from mdstriplinks.core import strip_links

app = FastAPI(title="Markdown Strip Links")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class StripRequest(BaseModel):
    markdown_text: str
    keep_images: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/strip")
def strip(payload: StripRequest) -> dict[str, str | int]:
    return strip_links(payload.markdown_text, keep_images=payload.keep_images)
