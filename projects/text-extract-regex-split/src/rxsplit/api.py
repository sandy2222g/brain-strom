"""FastAPI application for regex splitting."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import regex_split

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Regex Splitter")


class SplitRequest(BaseModel):
    text: str
    pattern: str
    maxsplit: int = 0


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/split")
def split(payload: SplitRequest) -> dict[str, list[str] | int]:
    try:
        return regex_split(
            payload.text,
            payload.pattern,
            maxsplit=payload.maxsplit,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
