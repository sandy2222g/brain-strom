"""FastAPI server for http-cors-allow-origin."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import match_origin

app = FastAPI(title="http-cors-allow-origin", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class OriginMatchRequest(BaseModel):
    request_origin: str
    allowed_origins: list[str] = Field(default_factory=list)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/match")
def match(payload: OriginMatchRequest) -> dict:
    try:
        return match_origin(
            request_origin=payload.request_origin,
            allowed_origins=payload.allowed_origins,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
