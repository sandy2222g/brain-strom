from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from jsonfmt.core import format_json

app = FastAPI(title="JSON Pretty & Minifier")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class FormatRequest(BaseModel):
    raw_text: str
    mode: str = "pretty"
    indent: int = 2
    sort_keys: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/format")
def format_endpoint(payload: FormatRequest) -> dict:
    try:
        return format_json(
            payload.raw_text,
            mode=payload.mode,
            indent=payload.indent,
            sort_keys=payload.sort_keys,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
