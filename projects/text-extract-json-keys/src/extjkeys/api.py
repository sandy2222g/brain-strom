from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from extjkeys.core import extract_keys

app = FastAPI(title="Text Extract JSON Keys")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ExtractRequest(BaseModel):
    raw_json: str
    unique: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/extract")
def extract(payload: ExtractRequest) -> dict[str, Any]:
    try:
        return extract_keys(payload.raw_json, unique=payload.unique)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
