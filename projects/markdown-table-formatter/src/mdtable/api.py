from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mdtable.core import format_table, parse_rows

app = FastAPI(title="Markdown Table Formatter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class FormatRequest(BaseModel):
    raw_text: str
    align: str = "left"


class FormatResponse(BaseModel):
    markdown: str
    rows: int
    cols: int


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/format", response_model=FormatResponse)
def format_endpoint(payload: FormatRequest) -> FormatResponse:
    try:
        rows = parse_rows(payload.raw_text)
        markdown = format_table(payload.raw_text, align=payload.align)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return FormatResponse(
        markdown=markdown,
        rows=len(rows),
        cols=max(len(row) for row in rows),
    )
