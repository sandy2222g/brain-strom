from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from wordcnt.core import count_words

app = FastAPI(title="Text Word Counter")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CountRequest(BaseModel):
    text: str
    min_length: int = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/count")
def count(payload: CountRequest) -> dict[str, int | float | str]:
    try:
        return count_words(payload.text, min_length=payload.min_length)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
