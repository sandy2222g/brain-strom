from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from txtrev.core import reverse_text

app = FastAPI(title="Text Reverse Tool")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ReverseRequest(BaseModel):
    text: str
    mode: str = "chars"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/reverse")
def reverse(payload: ReverseRequest) -> dict[str, str | int]:
    try:
        return reverse_text(payload.text, mode=payload.mode)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
