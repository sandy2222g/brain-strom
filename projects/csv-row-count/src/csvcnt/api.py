from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from csvcnt.core import count_csv

app = FastAPI(title="CSV Row Count")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CountRequest(BaseModel):
    csv_text: str
    has_header: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/count")
def count(payload: CountRequest) -> dict[str, Any]:
    try:
        return count_csv(payload.csv_text, has_header=payload.has_header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
