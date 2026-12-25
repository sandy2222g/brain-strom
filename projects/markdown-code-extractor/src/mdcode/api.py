from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mdcode.core import extract_code_blocks

app = FastAPI(title="Markdown Code Extractor")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ExtractRequest(BaseModel):
    markdown_text: str
    language: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/extract")
def extract_endpoint(payload: ExtractRequest) -> dict:
    return extract_code_blocks(payload.markdown_text, language=payload.language)
