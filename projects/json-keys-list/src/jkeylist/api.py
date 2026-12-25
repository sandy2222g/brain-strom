from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from jkeylist.core import list_json_paths

app = FastAPI(title="JSON Keys & Paths List")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class PathsRequest(BaseModel):
    raw_json: str
    include_arrays: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/paths")
def paths(payload: PathsRequest) -> dict[str, Any]:
    try:
        return list_json_paths(payload.raw_json, include_arrays=payload.include_arrays)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
