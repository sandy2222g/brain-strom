from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from textstats.core import analyze_text

app = FastAPI(title="Text Stats Analyzer")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class AnalyzeRequest(BaseModel):
    text: str
    wpm: int = 200


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/analyze")
def analyze_endpoint(payload: AnalyzeRequest) -> dict:
    try:
        return analyze_text(payload.text, wpm=payload.wpm)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
