from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from cronnext.core import next_runs

app = FastAPI(title="Cron Next Runs")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class RunsRequest(BaseModel):
    expr: str
    start_iso: str
    count: int = 5


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/runs")
def runs_endpoint(payload: RunsRequest) -> dict:
    try:
        return next_runs(payload.expr, payload.start_iso, count=payload.count)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
