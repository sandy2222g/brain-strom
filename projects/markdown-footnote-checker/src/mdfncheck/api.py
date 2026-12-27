from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mdfncheck.core import check_footnotes

app = FastAPI(title="Markdown Footnote Checker")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class CheckRequest(BaseModel):
    markdown_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/check")
def check_endpoint(payload: CheckRequest) -> dict:
    return check_footnotes(payload.markdown_text)
