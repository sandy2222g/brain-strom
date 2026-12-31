from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from jarrdedup.core import dedupe_array

app = FastAPI(title="JSON Array Dedupe")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class DedupeRequest(BaseModel):
    items: list[Any]
    key: str | None = None


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/dedupe")
def dedupe(payload: DedupeRequest) -> dict[str, Any]:
    try:
        return dedupe_array(payload.items, key=payload.key)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
