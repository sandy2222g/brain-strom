"""FastAPI app for Markdown Strip Plain."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import strip_markdown

app = FastAPI(title="Markdown Strip Plain")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class StripRequest(BaseModel):
    markdown_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/strip")
def strip_endpoint(req: StripRequest) -> dict[str, Any]:
    return strip_markdown(markdown_text=req.markdown_text)
