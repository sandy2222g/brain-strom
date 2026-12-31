from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from extcidr.core import extract_cidrs

app = FastAPI(title="Text Extract IPv4 CIDR")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ExtractRequest(BaseModel):
    text: str
    unique: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/extract")
def extract(payload: ExtractRequest) -> dict[str, Any]:
    return extract_cidrs(payload.text, unique=payload.unique)
