from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mdcheck.core import summarize_checklist

app = FastAPI(title="Markdown Checklist Summary")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class SummarizeRequest(BaseModel):
    markdown_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/summarize")
def summarize_endpoint(payload: SummarizeRequest) -> dict:
    return summarize_checklist(payload.markdown_text)
