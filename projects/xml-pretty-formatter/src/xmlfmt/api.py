from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from xmlfmt.core import format_xml

app = FastAPI(title="XML Pretty Formatter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class FormatRequest(BaseModel):
    raw_xml: str
    indent: int = 2


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/format")
def format_endpoint(payload: FormatRequest) -> dict:
    try:
        return format_xml(payload.raw_xml, indent=payload.indent)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
