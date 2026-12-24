from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from semverchk.core import SemverError, satisfies

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="SemVer Range Checker", version="1.0.0")


class CheckIn(BaseModel):
    version: str = Field(min_length=1, max_length=32)
    spec: str = Field(min_length=1, max_length=128)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/check")
def check(body: CheckIn) -> dict[str, Any]:
    try:
        return satisfies(body.version, body.spec)
    except SemverError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
