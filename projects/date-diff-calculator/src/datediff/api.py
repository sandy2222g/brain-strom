from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from datediff.core import diff_dates

app = FastAPI(title="Date Diff Calculator")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class DiffRequest(BaseModel):
    start_iso: str
    end_iso: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/diff")
def diff_endpoint(payload: DiffRequest) -> dict:
    try:
        return diff_dates(payload.start_iso, payload.end_iso)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
