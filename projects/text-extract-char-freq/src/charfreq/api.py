from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from charfreq.core import char_frequency

app = FastAPI(title="Text Extract Character Frequency")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class AnalyzeRequest(BaseModel):
    text: str
    top_n: int = 10
    ignore_whitespace: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/analyze")
def analyze(payload: AnalyzeRequest) -> dict[str, Any]:
    try:
        return char_frequency(
            payload.text,
            top_n=payload.top_n,
            ignore_whitespace=payload.ignore_whitespace,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
