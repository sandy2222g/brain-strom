from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from firstlast.core import head_tail_lines

app = FastAPI(title="Text Extract First & Last Lines")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class SliceRequest(BaseModel):
    text: str
    n: int = 3


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/slice")
def slice_lines(payload: SliceRequest) -> dict[str, Any]:
    try:
        return head_tail_lines(payload.text, n=payload.n)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
