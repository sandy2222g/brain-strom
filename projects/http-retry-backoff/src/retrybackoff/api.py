from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from retrybackoff.core import compute_schedule

app = FastAPI(title="HTTP Retry Backoff")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ScheduleRequest(BaseModel):
    attempts: int = 5
    base_ms: int = 500
    strategy: str = "exponential"
    max_ms: int = 30000


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/schedule")
def schedule_endpoint(payload: ScheduleRequest) -> dict:
    try:
        return compute_schedule(
            attempts=payload.attempts,
            base_ms=payload.base_ms,
            strategy=payload.strategy,
            max_ms=payload.max_ms,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
