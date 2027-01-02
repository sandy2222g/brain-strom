"""FastAPI application for text wrapping."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import fill_text

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Text Wrapper")


class FillRequest(BaseModel):
    text: str
    width: int = 70


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/fill")
def fill(payload: FillRequest) -> dict[str, str | int]:
    try:
        return fill_text(payload.text, width=payload.width)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
