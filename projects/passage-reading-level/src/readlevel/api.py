from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from readlevel.core import ReadError, analyze_text

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Passage Reading Level", version="1.0.0")


class TextIn(BaseModel):
    text: str = Field(min_length=1, max_length=20000)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/readability")
def readability(body: TextIn) -> dict[str, Any]:
    try:
        return analyze_text(body.text)
    except ReadError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
