"""FastAPI app for Text Indent Tool."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import adjust_indent

app = FastAPI(title="Text Indent Tool")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class AdjustRequest(BaseModel):
    text: str
    mode: str = "indent"
    size: int = 4


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/adjust")
def adjust_endpoint(req: AdjustRequest) -> dict[str, Any]:
    try:
        return adjust_indent(text=req.text, mode=req.mode, size=req.size)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
