from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from wrapchk.core import check_line_width

app = FastAPI(title="Text Extract Line Wrap Check")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CheckRequest(BaseModel):
    text: str
    max_width: int = 80


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/check")
def check(payload: CheckRequest) -> dict[str, Any]:
    try:
        return check_line_width(payload.text, max_width=payload.max_width)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
