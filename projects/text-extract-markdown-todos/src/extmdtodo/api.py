from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from extmdtodo.core import extract_todos

app = FastAPI(title="Text Extract Markdown Todos")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ExtractRequest(BaseModel):
    text: str
    only_open: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/extract")
def extract(payload: ExtractRequest) -> dict[str, Any]:
    return extract_todos(payload.text, only_open=payload.only_open)
