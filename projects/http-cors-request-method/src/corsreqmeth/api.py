"""FastAPI server for http-cors-request-method."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import check_request_method

app = FastAPI(title="http-cors-request-method", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class RequestMethodPayload(BaseModel):
    method: str
    allowed: list[str] = Field(default_factory=list)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/check")
def check(payload: RequestMethodPayload) -> dict:
    try:
        return check_request_method(method=payload.method, allowed=payload.allowed)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
