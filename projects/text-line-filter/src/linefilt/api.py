from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from linefilt.core import filter_lines

app = FastAPI(title="Text Line Filter")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class FilterRequest(BaseModel):
    text: str
    pattern: str
    mode: str = "contains"
    invert: bool = False
    ignore_case: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/filter")
def do_filter(payload: FilterRequest) -> dict[str, str | int]:
    try:
        return filter_lines(
            payload.text,
            payload.pattern,
            mode=payload.mode,
            invert=payload.invert,
            ignore_case=payload.ignore_case,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
