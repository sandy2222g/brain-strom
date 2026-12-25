from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from jstrunesc.core import unescape_json_string

app = FastAPI(title="JSON String Unescape")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class UnescapeRequest(BaseModel):
    raw: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/unescape")
def unescape(payload: UnescapeRequest) -> dict[str, str | int]:
    try:
        return unescape_json_string(payload.raw)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
