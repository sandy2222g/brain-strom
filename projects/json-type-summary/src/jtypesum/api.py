from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from jtypesum.core import summarize_types

app = FastAPI(title="JSON Type Summary")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class SummarizeRequest(BaseModel):
    raw_json: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/summarize")
def summarize(payload: SummarizeRequest) -> dict[str, Any]:
    try:
        return summarize_types(payload.raw_json)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
