"""FastAPI server for http-json-to-headers."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import json_to_headers

app = FastAPI(title="http-json-to-headers", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ConvertRequest(BaseModel):
    headers: dict = Field(default_factory=dict)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/convert")
def convert(payload: ConvertRequest) -> dict:
    try:
        return json_to_headers(payload.headers)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
