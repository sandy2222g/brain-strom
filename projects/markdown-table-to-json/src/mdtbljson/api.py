from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mdtbljson.core import parse_markdown_table

app = FastAPI(title="Markdown Table to JSON")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ParseRequest(BaseModel):
    markdown_text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/parse")
def parse_endpoint(payload: ParseRequest) -> dict:
    try:
        return parse_markdown_table(payload.markdown_text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
