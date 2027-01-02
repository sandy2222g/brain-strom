"""FastAPI application for glob matching."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import match_globs

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Glob Matcher")


class MatchRequest(BaseModel):
    lines: list[str]
    pattern: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/match")
def match(payload: MatchRequest) -> dict[str, list[str] | int]:
    try:
        return match_globs(payload.lines, payload.pattern)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
