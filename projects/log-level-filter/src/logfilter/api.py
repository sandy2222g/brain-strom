from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from logfilter.core import filter_logs

app = FastAPI(title="Log Level Filter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class FilterRequest(BaseModel):
    text: str
    min_level: str = "DEBUG"
    query: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/filter")
def filter_endpoint(payload: FilterRequest) -> dict:
    try:
        return filter_logs(payload.text, min_level=payload.min_level, query=payload.query)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
