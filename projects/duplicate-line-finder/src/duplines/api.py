from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from duplines.core import find_duplicates

app = FastAPI(title="Duplicate Line Finder")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class AnalyzeRequest(BaseModel):
    text: str
    ignore_case: bool = False
    trim: bool = True
    ignore_blank: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/analyze")
def analyze_endpoint(payload: AnalyzeRequest) -> dict:
    return find_duplicates(
        payload.text,
        ignore_case=payload.ignore_case,
        trim=payload.trim,
        ignore_blank=payload.ignore_blank,
    )
