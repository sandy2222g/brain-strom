from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from csvslice.core import slice_csv

app = FastAPI(title="CSV Row Slice")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class SliceRequest(BaseModel):
    csv_text: str
    offset: int = 0
    limit: int = 10


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/slice")
def do_slice(payload: SliceRequest) -> dict[str, str | int]:
    try:
        return slice_csv(payload.csv_text, offset=payload.offset, limit=payload.limit)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
