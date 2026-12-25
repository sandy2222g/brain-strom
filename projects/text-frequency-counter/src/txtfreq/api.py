from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from txtfreq.core import count_frequencies

app = FastAPI(title="Text Frequency Counter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class CountRequest(BaseModel):
    text: str
    top_n: int = 10
    ignore_stopwords: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/count")
def count_endpoint(payload: CountRequest) -> dict:
    try:
        return count_frequencies(
            payload.text,
            top_n=payload.top_n,
            ignore_stopwords=payload.ignore_stopwords,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
