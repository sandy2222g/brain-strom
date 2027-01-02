from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from finnewline.core import check_final_newline

app = FastAPI(title="Text Extract Final Newline Check")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CheckRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/check")
def check(payload: CheckRequest) -> dict[str, Any]:
    return check_final_newline(payload.text)
