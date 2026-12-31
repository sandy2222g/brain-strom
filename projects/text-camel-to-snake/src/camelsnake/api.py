from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from camelsnake.core import convert_identifiers

app = FastAPI(title="Text Identifier Case Converter")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ConvertRequest(BaseModel):
    text: str
    target: str = "snake"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/convert")
def convert(payload: ConvertRequest) -> dict[str, str | int]:
    try:
        return convert_identifiers(payload.text, target=payload.target)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
