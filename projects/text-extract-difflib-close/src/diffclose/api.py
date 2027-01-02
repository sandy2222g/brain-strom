"""FastAPI application for close match finding."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import close_matches

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Close Match Finder")


class MatchRequest(BaseModel):
    word: str
    candidates: list[str]
    n: int = 3
    cutoff: float = 0.6


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/match")
def match(payload: MatchRequest) -> dict[str, list[str] | int]:
    try:
        return close_matches(
            payload.word,
            payload.candidates,
            n=payload.n,
            cutoff=payload.cutoff,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
