from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from jvalext.core import extract_values

app = FastAPI(title="JSON Value Extract")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ExtractRequest(BaseModel):
    data: Any
    key: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/extract")
def extract(payload: ExtractRequest) -> dict[str, Any]:
    try:
        return extract_values(payload.data, payload.key)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
