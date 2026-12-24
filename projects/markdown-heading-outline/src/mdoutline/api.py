from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mdoutline.core import extract_outline

app = FastAPI(title="Markdown Heading Outline")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class OutlineRequest(BaseModel):
    markdown_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/outline")
def outline_endpoint(payload: OutlineRequest) -> dict:
    return extract_outline(payload.markdown_text)
