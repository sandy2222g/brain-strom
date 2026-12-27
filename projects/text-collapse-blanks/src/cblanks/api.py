from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from cblanks.core import collapse_blanks

app = FastAPI(title="Text Collapse Blanks")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CollapseRequest(BaseModel):
    text: str
    max_consecutive: int = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/collapse")
def collapse(payload: CollapseRequest) -> dict[str, str | int]:
    try:
        return collapse_blanks(payload.text, max_consecutive=payload.max_consecutive)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
