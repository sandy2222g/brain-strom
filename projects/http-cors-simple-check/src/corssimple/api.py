"""FastAPI server for http-cors-simple-check."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import is_simple_request

app = FastAPI(title="http-cors-simple-check", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class SimpleCheckRequest(BaseModel):
    method: str
    content_type: str = ""
    headers: list[str] = Field(default_factory=list)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/check")
def check(payload: SimpleCheckRequest) -> dict:
    try:
        return is_simple_request(
            method=payload.method,
            content_type=payload.content_type,
            headers=payload.headers,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
