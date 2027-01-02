"""FastAPI application for fnmatch filtering."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import filter_globs

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Glob Line Filter")


class FilterRequest(BaseModel):
    lines: list[str]
    pattern: str
    invert: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/filter")
def filter_endpoint(payload: FilterRequest) -> dict[str, list[str] | int]:
    try:
        return filter_globs(payload.lines, payload.pattern, invert=payload.invert)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
