from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from httpcnt.core import count_http_codes

app = FastAPI(title="Text Extract HTTP Code Count")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CountRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/count")
def count(payload: CountRequest) -> dict[str, Any]:
    return count_http_codes(payload.text)
