from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from wraplines.core import wrap_lines

app = FastAPI(title="Text Wrap Lines")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class WrapRequest(BaseModel):
    text: str
    width: int = 72


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/wrap")
def wrap(payload: WrapRequest) -> dict[str, str | int]:
    try:
        return wrap_lines(payload.text, width=payload.width)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
