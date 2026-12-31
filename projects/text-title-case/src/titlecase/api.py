from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from titlecase.core import to_title_case

app = FastAPI(title="Text Title Case")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ConvertRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/convert")
def convert(payload: ConvertRequest) -> dict[str, str | int]:
    return to_title_case(payload.text)
