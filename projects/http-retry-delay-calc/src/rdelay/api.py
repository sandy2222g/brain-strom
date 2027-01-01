"""FastAPI server for http-retry-delay-calc."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import calc_backoff_delay

app = FastAPI(title="http-retry-delay-calc", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class DelayRequest(BaseModel):
    attempt: int
    base_ms: int = 500
    cap_ms: int = 30000


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/calc")
def calc(payload: DelayRequest) -> dict:
    try:
        return calc_backoff_delay(
            attempt=payload.attempt,
            base_ms=payload.base_ms,
            cap_ms=payload.cap_ms,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
