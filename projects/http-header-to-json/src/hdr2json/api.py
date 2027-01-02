"""FastAPI server for http-header-to-json."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import headers_to_json

app = FastAPI(title="http-header-to-json", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ConvertRequest(BaseModel):
    raw_headers: str
    lowercase_keys: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/convert")
def convert(payload: ConvertRequest) -> dict:
    return headers_to_json(
        raw_headers=payload.raw_headers,
        lowercase_keys=payload.lowercase_keys,
    )
