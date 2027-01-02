"""FastAPI application for context diff generation."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import context_diff

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Context Diff Generator")


class DiffRequest(BaseModel):
    left: str
    right: str
    n: int = 3


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/diff")
def diff(payload: DiffRequest) -> dict[str, str | bool | int]:
    try:
        return context_diff(payload.left, payload.right, n=payload.n)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
