from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from csvrename.core import rename_headers

app = FastAPI(title="CSV Header Renamer")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class RenameRequest(BaseModel):
    csv_text: str
    mapping: dict[str, str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/rename")
def rename(payload: RenameRequest) -> dict[str, Any]:
    try:
        return rename_headers(payload.csv_text, payload.mapping)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
